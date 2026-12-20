from __future__ import annotations

import asyncio
import hashlib
import hmac
import json
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import pytest
from aiohttp import CookieJar
from aiohttp.test_utils import TestClient, TestServer

from core.billing import StripeAPIError, StripeBillingClient
from core.web_account_service import create_web_app

pytestmark = [pytest.mark.unit, pytest.mark.user, pytest.mark.asyncio]
ORIGIN = "http://localhost:8080"


class Accounts:
    def __init__(self):
        # Stripe's live-mode flag is a boolean alongside the account's text fields.
        self.users: dict[str, dict[str, Any]] = {
            "trial-user": {
                "email": "trial@example.com",
                "account_status": "active",
                "timezone": "America/Regina",
                "subscription_status": "trialing",
                "trial_ends_at": "2099-11-06 12:00:00",
                "stripe_customer_id": "",
                "stripe_subscription_id": "",
                "billing_grace_ends_at": "",
            }
        }

    def by_email(self, email):
        return next(
            (
                (uid, account)
                for uid, account in self.users.items()
                if account["email"] == email
            ),
            None,
        )

    def get(self, uid):
        return self.users.get(uid, {})

    def documents(self, uid):
        return {"account": self.users[uid], "context": {"preferred_name": "Trial"}}

    def update_billing(self, uid, updates):
        self.users[uid].update(updates)
        return True

    def by_billing_reference(self, customer_id="", subscription_id=""):
        return next(
            (
                (uid, account)
                for uid, account in self.users.items()
                if (customer_id and account.get("stripe_customer_id") == customer_id)
                or (
                    subscription_id
                    and account.get("stripe_subscription_id") == subscription_id
                )
            ),
            None,
        )


class Billing:
    test_mode = False
    def __init__(self):
        self.checkout = None
        self.portal = None
        self.subscriptions: dict[str, dict[str, Any]] = {
            "sub_1": {
                "id": "sub_1",
                "customer": "cus_1",
                "status": "active",
                "livemode": True,
                "metadata": {"mhm_user_id": "trial-user"},
            }
        }
        self.verifier = StripeBillingClient(
            secret_key="rk_live_example",
            webhook_secret="whsec_test",
            wall_clock=lambda: 1000,
        )

    def checkout_configured(self, plan=None):
        return True

    async def create_checkout_session(self, **kwargs):
        self.checkout = kwargs
        return {"url": "https://checkout.stripe.com/c/pay/test"}

    async def create_portal_session(self, **kwargs):
        self.portal = kwargs
        return {"url": "https://billing.stripe.com/p/session/test"}

    async def retrieve_subscription(self, subscription_id):
        return dict(self.subscriptions[subscription_id])

    def verify_webhook(self, payload, signature):
        return self.verifier.verify_webhook(payload, signature)


@asynccontextmanager
async def web_client(app):
    server = TestServer(app)
    await server.start_server(shutdown_timeout=1)
    client = TestClient(server, cookie_jar=CookieJar(unsafe=True))
    try:
        await client.start_server()
        yield client
    finally:
        await client.close()


async def signed_in_client(accounts, billing):
    sent = []
    app = create_web_app(
        accounts=accounts,
        billing=billing,
        mailer=lambda email, code: sent.append((email, code)),
        origin=ORIGIN,
        proxy_secret="",
    )
    context = web_client(app)
    client = await context.__aenter__()
    response = await client.post(
        "/api/auth/request-code",
        json={
            "email": "trial@example.com",
            "mode": "login",
            "timezone": "America/Regina",
        },
        headers={"Origin": ORIGIN},
    )
    challenge = (await response.json())["challenge"]
    await client.post(
        "/api/auth/verify",
        json={"challenge": challenge, "code": sent[-1][1]},
        headers={"Origin": ORIGIN},
    )
    return context, client


async def test_signed_in_trial_can_open_checkout_and_sees_safe_billing_summary():
    accounts, billing = Accounts(), Billing()
    context, client = await signed_in_client(accounts, billing)
    try:
        account = await (await client.get("/api/account")).json()
        assert account["billing"]["status"] == "trialing"
        assert "stripe_customer_id" not in account["billing"]
        response = await client.post(
            "/api/billing/checkout", json={"plan": "discord"}, headers={"Origin": ORIGIN}
        )
        assert response.status == 200
        assert (await response.json())["url"].startswith("https://checkout.stripe.com/")
        assert billing.checkout is not None
        assert billing.checkout["user_id"] == "trial-user"
        assert billing.checkout["email"] == "trial@example.com"
    finally:
        await context.__aexit__(None, None, None)


async def test_subscribed_account_can_open_customer_portal():
    accounts, billing = Accounts(), Billing()
    accounts.users["trial-user"].update(
        {
            "subscription_status": "active",
            "stripe_customer_id": "cus_1",
            "stripe_subscription_id": "sub_1",
        }
    )
    context, client = await signed_in_client(accounts, billing)
    try:
        response = await client.post(
            "/api/billing/portal", json={}, headers={"Origin": ORIGIN}
        )
        assert response.status == 200
        assert (await response.json())["url"].startswith("https://billing.stripe.com/")
        assert billing.portal is not None
        assert billing.portal["customer_id"] == "cus_1"
    finally:
        await context.__aexit__(None, None, None)


async def test_billing_failures_explain_unchanged_state_and_recovery():
    accounts, billing = Accounts(), Billing()
    context, client = await signed_in_client(accounts, billing)
    try:
        async def fail_checkout(**_kwargs):
            raise StripeAPIError("private checkout diagnostic")

        billing.create_checkout_session = fail_checkout
        checkout = await client.post(
            "/api/billing/checkout", json={"plan": "discord"}, headers={"Origin": ORIGIN}
        )
        assert checkout.status == 503
        checkout_message = (await checkout.json())["error"]
        assert checkout_message == (
            "Secure checkout is temporarily unavailable. Your current access has not "
            "changed. Please wait a moment and try again."
        )
        assert "private checkout diagnostic" not in checkout_message

        accounts.users["trial-user"].update(
            {
                "subscription_status": "active",
                "stripe_customer_id": "cus_1",
                "stripe_subscription_id": "sub_1",
            }
        )

        async def fail_portal(**_kwargs):
            raise StripeAPIError("private portal diagnostic")

        billing.create_portal_session = fail_portal
        portal = await client.post(
            "/api/billing/portal", json={}, headers={"Origin": ORIGIN}
        )
        assert portal.status == 503
        portal_message = (await portal.json())["error"]
        assert portal_message == (
            "Billing management is temporarily unavailable. Your subscription has "
            "not changed. Please wait a moment and try again."
        )
        assert "private portal diagnostic" not in portal_message
    finally:
        await context.__aexit__(None, None, None)


def signed_payload(event):
    payload = json.dumps({"livemode": True, **event}, separators=(",", ":")).encode()
    digest = hmac.new(b"whsec_test", b"1000." + payload, hashlib.sha256).hexdigest()
    return payload, f"t=1000,v1={digest}"


@pytest.mark.parametrize("requested,price,expected", [("phone", "price_phone", "phone"), ("phone", "price_discord", "discord"), ("phone", "unknown", "")])
async def test_webhook_plan_is_reconciled_from_current_price(monkeypatch, requested, price, expected):
    from core import config
    from core.channel_access import channel_allowed

    monkeypatch.setattr(config, "STRIPE_DISCORD_PRICE_ID", "price_discord")
    monkeypatch.setattr(config, "STRIPE_PHONE_PRICE_ID", "price_phone")
    accounts, billing = Accounts(), Billing()
    account = accounts.users["trial-user"]
    account.update(
        subscription_status="active",
        subscription_plan="phone",
        billing_livemode=True,
        stripe_customer_id="cus_1",
        stripe_subscription_id="sub_1",
        stripe_price_id="price_phone",
    )
    assert channel_allowed(account, "sms")
    billing.subscriptions["sub_1"].update({
        "metadata": {"mhm_user_id": "trial-user", "mhm_plan": requested},
        "items": {"data": [{"price": {"id": price}, "quantity": 1}]},
    })
    app = create_web_app(accounts=accounts, billing=billing, mailer=lambda *_: None, origin=ORIGIN, proxy_secret="")
    async with web_client(app) as client:
        body, signature = signed_payload({"id": "evt_plan", "type": "customer.subscription.updated",
                                          "data": {"object": {"id": "sub_1", "metadata": {"mhm_plan": "phone"}}}})
        response = await client.post("/api/billing/webhook", data=body,
                                    headers={"Content-Type": "application/json", "Stripe-Signature": signature})
        assert response.status == 200
        assert account["subscription_plan"] == expected
        assert account["stripe_price_id"] == price
        assert channel_allowed(account, "sms") is (expected == "phone")


@pytest.mark.parametrize("plan", ["discord", "phone"])
async def test_checkout_accepts_only_the_named_server_plan(plan):
    accounts, billing = Accounts(), Billing()
    context, client = await signed_in_client(accounts, billing)
    try:
        response = await client.post("/api/billing/checkout", json={"plan": plan}, headers={"Origin": ORIGIN})
        assert response.status == 200
        assert billing.checkout is not None
        assert billing.checkout["plan"] == plan
        for payload in [{}, {"plan": "free"}, {"plan": []}, {"plan": plan, "price": "cheap"}]:
            assert (await client.post("/api/billing/checkout", json=payload, headers={"Origin": ORIGIN})).status == 400
    finally:
        await context.__aexit__(None, None, None)


async def test_public_test_mode_checkout_is_disabled(monkeypatch):
    from core.web_account_service import WebGateway

    accounts, billing = Accounts(), Billing()
    billing.test_mode = True
    async def authenticated(_self, _request):
        return "trial-user", accounts.users["trial-user"]
    monkeypatch.setattr(WebGateway, "authenticated_account", authenticated)
    app = create_web_app(accounts=accounts, billing=billing, mailer=lambda *_: None,
                         origin="https://mhm.example", proxy_secret="s" * 32)
    async with web_client(app) as client:
        response = await client.post("/api/billing/checkout", json={"plan": "phone"},
                                     headers={"Origin": "https://mhm.example", "X-MHM-Proxy-Secret": "s" * 32})
        assert response.status == 503
        assert billing.checkout is None


async def post_subscription_event(client, event_id, subscription_id, kind="invoice.paid"):
    payload = {"customer": "cus_1", "subscription": subscription_id}
    if kind.startswith("customer.subscription."):
        payload["id"] = subscription_id
    body, signature = signed_payload(
        {"id": event_id, "type": kind, "data": {"object": payload}}
    )
    return await client.post(
        "/api/billing/webhook", data=body,
        headers={"Content-Type": "application/json", "Stripe-Signature": signature},
    )


async def test_delayed_invoice_pair_after_downgrade_and_cancellation(monkeypatch):
    """Reorder the two payment events observed for one Stripe sandbox invoice."""
    from core.channel_access import channel_allowed

    monkeypatch.setattr("core.config.STRIPE_PHONE_PRICE_ID", "price_phone")
    monkeypatch.setattr("core.config.STRIPE_DISCORD_PRICE_ID", "price_discord")
    accounts, billing = Accounts(), Billing()
    account = accounts.users["trial-user"]
    current = billing.subscriptions["sub_1"]
    current["items"] = {"data": [{"price": {"id": "price_phone"}}]}
    app = create_web_app(
        accounts=accounts, billing=billing, origin=ORIGIN, proxy_secret=""
    )
    invoice = {
        "id": "in_original",
        "customer": "cus_1",
        "parent": {"subscription_details": {"subscription": "sub_1"}},
    }
    async with web_client(app) as client:

        async def notify(event_id, kind, live=True):
            body, signature = signed_payload(
                {
                    "id": event_id,
                    "type": kind,
                    "livemode": live,
                    "data": {"object": invoice},
                }
            )
            return await client.post(
                "/api/billing/webhook",
                data=body,
                headers={"Stripe-Signature": signature},
            )

        # Even an otherwise valid signature cannot authorize cross-mode traffic.
        before = dict(account)
        assert (await notify("evt_test", "invoice.paid", False)).status == 400
        assert account == before
        assert (await notify("evt_paid", "invoice.paid")).status == 200
        assert channel_allowed(account, "sms")
        current["items"] = {"data": [{"price": {"id": "price_discord"}}]}
        changed = "customer.subscription.updated"
        assert (
            await post_subscription_event(client, "evt_lower", "sub_1", changed)
        ).status == 200
        assert account["subscription_plan"] == "discord"
        assert not channel_allowed(account, "sms")
        current["status"] = "canceled"
        deleted = "customer.subscription.deleted"
        assert (
            await post_subscription_event(client, "evt_end", "sub_1", deleted)
        ).status == 200
        assert account["subscription_status"] == "canceled"
        # The second notification is a distinct event, then each ID repeats.
        assert (await notify("evt_success", "invoice.payment_succeeded")).status == 200
        for event_id, kind in (
            ("evt_paid", "invoice.paid"),
            ("evt_success", "invoice.payment_succeeded"),
        ):
            replay = await notify(event_id, kind)
            assert (await replay.json())["duplicate"] is True
            assert account["billing_processed_event_ids"].count(event_id) == 1
        assert account["subscription_status"] == "canceled"
        assert not channel_allowed(account, "sms")


async def test_replacement_survives_old_subscription_notifications(monkeypatch):
    from core.channel_access import channel_allowed

    monkeypatch.setattr("core.config.STRIPE_PHONE_PRICE_ID", "price_phone")
    monkeypatch.setattr("core.config.STRIPE_DISCORD_PRICE_ID", "price_discord")
    accounts, billing = Accounts(), Billing()
    account = accounts.users["trial-user"]
    old = billing.subscriptions["sub_1"]
    old.update(created=100, items={"data": [{"price": {"id": "price_phone"}}]})
    app = create_web_app(accounts=accounts, billing=billing, origin=ORIGIN, proxy_secret="")
    async with web_client(app) as client:
        assert (await post_subscription_event(client, "evt_first", "sub_1")).status == 200
        assert channel_allowed(account, "sms")
        old["status"] = "canceled"
        deleted = "customer.subscription.deleted"
        assert (await post_subscription_event(client, "evt_end", "sub_1", deleted)).status == 200
        assert not channel_allowed(account, "sms")
        billing.subscriptions["sub_2"] = dict(old, id="sub_2", created=200, status="active")
        assert (await post_subscription_event(client, "evt_new", "sub_2")).status == 200
        assert channel_allowed(account, "sms")
        for kind in (deleted, "invoice.paid", "invoice.payment_failed"):
            assert (await post_subscription_event(client, "late_" + kind, "sub_1", kind)).status == 200
            assert account["stripe_subscription_id"] == "sub_2"
            assert channel_allowed(account, "sms")
        billing.subscriptions["sub_2"]["items"] = {"data": [{"price": {"id": "price_discord"}}]}
        for _ in range(2):
            assert (await post_subscription_event(client, "evt_down", "sub_2", "customer.subscription.updated")).status == 200
        assert (await post_subscription_event(client, "evt_late", "sub_2")).status == 200
        assert account["subscription_plan"] == "discord"
        assert not channel_allowed(account, "sms")
        assert list(account["billing_processed_event_ids"]).count("evt_down") == 1


async def test_overlapping_paid_and_cancel_events_cannot_restore_access(monkeypatch):
    accounts, billing = Accounts(), Billing()
    started, release = asyncio.Event(), asyncio.Event()
    retrieve = billing.retrieve_subscription

    async def delayed_read(subscription_id):
        snapshot = await retrieve(subscription_id)
        if not started.is_set():
            started.set()
            await release.wait()
        return snapshot

    monkeypatch.setattr(billing, "retrieve_subscription", delayed_read)
    app = create_web_app(accounts=accounts, billing=billing, origin=ORIGIN, proxy_secret="")
    async with web_client(app) as client:
        paid = asyncio.create_task(post_subscription_event(client, "evt_paid", "sub_1"))
        await asyncio.wait_for(started.wait(), 3)
        billing.subscriptions["sub_1"]["status"] = "canceled"
        cancel = asyncio.create_task(post_subscription_event(
            client, "evt_end", "sub_1", "customer.subscription.deleted"
        ))
        # Allow a concurrent handler to commit if it can bypass the first read.
        await asyncio.wait({cancel}, timeout=0.25)
        release.set()
        assert [r.status for r in await asyncio.gather(paid, cancel)] == [200, 200]
        assert accounts.users["trial-user"]["subscription_status"] == "canceled"


@pytest.mark.parametrize("failure", ["provider", "storage", "ambiguous"])
async def test_failed_reconciliation_is_retryable_once(monkeypatch, failure):
    accounts, billing = Accounts(), Billing()
    account = accounts.users["trial-user"]
    account.update(stripe_subscription_id="sub_old", stripe_customer_id="cus_1",
                   subscription_status="canceled")
    billing.subscriptions["sub_old"] = dict(
        billing.subscriptions["sub_1"], id="sub_old", status="canceled", created=100
    )
    billing.subscriptions["sub_1"]["created"] = 200

    async def unavailable(_subscription_id):
        raise StripeAPIError("provider timeout")

    app = create_web_app(accounts=accounts, billing=billing, origin=ORIGIN, proxy_secret="")
    async with web_client(app) as client:
        before = dict(account)
        with monkeypatch.context() as patch:
            if failure == "provider":
                patch.setattr(billing, "retrieve_subscription", unavailable)
            elif failure == "storage":
                patch.setattr(accounts, "update_billing", lambda *_: False)
            else:
                patch.setitem(billing.subscriptions["sub_1"], "created", 100)
            assert (await post_subscription_event(client, "evt_retry", "sub_1")).status == 503
            assert account == before
        assert (await post_subscription_event(client, "evt_retry", "sub_1")).status == 200
        assert account["subscription_status"] == "active"
        replay = await post_subscription_event(client, "evt_retry", "sub_1")
        assert (await replay.json())["duplicate"] is True
        assert account["billing_processed_event_ids"] == ["evt_retry"]


async def test_signed_webhooks_reconcile_current_state_and_ignore_replays():
    accounts, billing = Accounts(), Billing()
    app = create_web_app(
        accounts=accounts,
        billing=billing,
        mailer=lambda _email, _code: None,
        origin=ORIGIN,
        proxy_secret="",
    )
    async with web_client(app) as client:
        completed, signature = signed_payload(
            {
                "id": "evt_checkout",
                "type": "checkout.session.completed",
                "data": {
                    "object": {
                        "client_reference_id": "trial-user",
                        "customer": "cus_1",
                        "subscription": "sub_1",
                        "payment_status": "paid",
                    }
                },
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=completed,
            headers={"Content-Type": "application/json", "Stripe-Signature": signature},
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "active"
        assert accounts.users["trial-user"]["stripe_customer_id"] == "cus_1"
        assert accounts.users["trial-user"]["billing_processed_event_ids"] == [
            "evt_checkout"
        ]

        duplicate = await client.post(
            "/api/billing/webhook",
            data=completed,
            headers={"Content-Type": "application/json", "Stripe-Signature": signature},
        )
        assert duplicate.status == 200
        assert (await duplicate.json())["duplicate"] is True

        billing.subscriptions["sub_1"]["status"] = "past_due"

        failed, signature = signed_payload(
            {
                "id": "evt_failed",
                "type": "invoice.payment_failed",
                "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=failed,
            headers={"Content-Type": "application/json", "Stripe-Signature": signature},
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "past_due"
        assert accounts.users["trial-user"]["billing_grace_ends_at"]

        grace_end = accounts.users["trial-user"]["billing_grace_ends_at"]
        repeated_failure, repeated_signature = signed_payload(
            {
                "id": "evt_failed_again",
                "type": "invoice.payment_failed",
                "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=repeated_failure,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": repeated_signature,
            },
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["billing_grace_ends_at"] == grace_end

        billing.subscriptions["sub_1"]["status"] = "active"
        recovered, recovered_signature = signed_payload(
            {
                "id": "evt_recovered",
                "type": "invoice.paid",
                "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=recovered,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": recovered_signature,
            },
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "active"
        assert accounts.users["trial-user"]["billing_grace_ends_at"] == ""

        delayed_failure, delayed_signature = signed_payload(
            {
                "id": "evt_delayed_failure",
                "type": "invoice.payment_failed",
                "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=delayed_failure,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": delayed_signature,
            },
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "active"
        assert accounts.users["trial-user"]["billing_grace_ends_at"] == ""
        assert grace_end

        billing.subscriptions["sub_1"]["status"] = "canceled"
        canceled, canceled_signature = signed_payload(
            {
                "id": "evt_canceled",
                "type": "customer.subscription.deleted",
                "data": {
                    "object": {
                        "id": "sub_1",
                        "customer": "cus_1",
                        "status": "canceled",
                        "metadata": {"mhm_user_id": "trial-user"},
                    }
                },
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=canceled,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": canceled_signature,
            },
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "canceled"

        delayed_paid, delayed_paid_signature = signed_payload(
            {
                "id": "evt_delayed_paid",
                "type": "invoice.paid",
                "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
            }
        )
        response = await client.post(
            "/api/billing/webhook",
            data=delayed_paid,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": delayed_paid_signature,
            },
        )
        assert response.status == 200
        assert accounts.users["trial-user"]["subscription_status"] == "canceled"

        bad = await client.post(
            "/api/billing/webhook",
            data=failed,
            headers={
                "Content-Type": "application/json",
                "Stripe-Signature": "t=1000,v1=bad",
            },
        )
        assert bad.status == 400


async def test_invoice_parent_subscription_can_resolve_account_before_checkout_event():
    accounts, billing = Accounts(), Billing()
    app = create_web_app(
        accounts=accounts,
        billing=billing,
        mailer=lambda _email, _code: None,
        origin=ORIGIN,
        proxy_secret="",
    )
    event, signature = signed_payload(
        {
            "id": "evt_invoice_first",
            "type": "invoice.paid",
            "data": {
                "object": {
                    "customer": "cus_1",
                    "parent": {
                        "subscription_details": {"subscription": "sub_1"}
                    },
                }
            },
        }
    )
    async with web_client(app) as client:
        response = await client.post(
            "/api/billing/webhook",
            data=event,
            headers={"Content-Type": "application/json", "Stripe-Signature": signature},
        )
        assert response.status == 200
    assert accounts.users["trial-user"]["subscription_status"] == "active"
    assert accounts.users["trial-user"]["stripe_subscription_id"] == "sub_1"


@pytest.mark.parametrize(("channel", "plan"), [("sms", "phone"), ("whatsapp", "whatsapp")])
async def test_setup_phone_checkout_charges_now_and_returns_to_delivery(channel, plan):
    accounts, billing = Accounts(), Billing()
    context, client = await signed_in_client(accounts, billing)
    try:
        response = await client.post("/api/billing/checkout", json={"plan": plan, "setup_channel": channel}, headers={"Origin": ORIGIN})
        assert response.status == 200
        assert billing.checkout is not None
        assert billing.checkout["trial_end"] is None
        assert billing.checkout["plan"] == plan
        assert "/setup.html?" in billing.checkout["success_url"]
        assert f"setup_channel={channel}" in billing.checkout["success_url"]
        assert f"setup_channel={channel}" in billing.checkout["cancel_url"]
        for invalid in [None, [], "email", "discord", "whatsapp" if channel == "sms" else "sms"]:
            response = await client.post("/api/billing/checkout", json={"plan": plan, "setup_channel": invalid}, headers={"Origin": ORIGIN})
            assert response.status == 400
    finally:
        await context.__aexit__(None, None, None)


async def test_signed_stripe_webhook_at_period_boundary(monkeypatch):
    """Future phases cannot affect the current tier. Accept only signed test events."""
    from core.channel_access import channel_allowed

    monkeypatch.setattr("core.config.STRIPE_PHONE_PRICE_ID", "price_phone")
    monkeypatch.setattr("core.config.STRIPE_DISCORD_PRICE_ID", "price_discord")
    billing = Billing()
    accounts = Accounts()
    state = accounts.users["trial-user"]
    state["stripe_customer_id"] = "cus_1"
    verifier = StripeBillingClient(
        secret_key="rk_test_example",
        webhook_secret="whsec_test",
        wall_clock=lambda: 1000,
    )
    monkeypatch.setattr(
        verifier, "retrieve_subscription", billing.retrieve_subscription
    )
    sub = billing.subscriptions["sub_1"]
    sub.update(
        livemode=False,
        schedule="sub_sched_1",
        items={"data": [{"price": {"id": "price_phone"}}]},
    )
    app = create_web_app(accounts=accounts, billing=verifier, origin=ORIGIN, proxy_secret="")
    path = "/api/billing/webhook"
    async with web_client(app) as client:
        assert (await client.post(path, data=b"{}")).status == 400

        async def deliver(event_id, live=False):
            payload, signature = signed_payload(
                {
                    "id": event_id,
                    "type": "customer.subscription.updated",
                    "livemode": live,
                    "data": {"object": {"id": "sub_1", "customer": "cus_1"}},
                }
            )
            return await client.post(
                path, data=payload, headers={"Stripe-Signature": signature}
            )

        assert (await deliver("evt_live", True)).status == 400
        assert "subscription_plan" not in state
        assert (await deliver("evt_before")).status == 200
        assert state["subscription_plan"] == "phone"
        assert not channel_allowed(state, "sms")
        sub["items"] = {"data": [{"price": {"id": "price_discord"}}]}
        assert (await deliver("evt_boundary")).status == 200
        assert state["subscription_plan"] == "discord"
        assert (await (await deliver("evt_before")).json())["duplicate"]
        sub["status"] = "canceled"
        assert (await deliver("evt_canceled")).status == 200
        assert state["subscription_status"] == "canceled"


@pytest.mark.parametrize("delayed", [False, True])
@pytest.mark.skipif(
    not (Path(__file__).resolve().parents[2] / "scripts" / "run_stripe_rehearsal.py").is_file(),
    reason="Local rehearsal script is absent",
)
async def test_rehearsal_requires_same_signed_payment_after_cancellation(
    monkeypatch, delayed, caplog, capsys
):
    from scripts.run_stripe_rehearsal import (
        MemoryAccount,
        PaymentReplay,
        receiver,
        wait_for_tunnel,
    )

    monkeypatch.setattr("core.config.STRIPE_DISCORD_PRICE_ID", "price_discord")
    account, replay = MemoryAccount("cus_1"), PaymentReplay(delayed=delayed)
    billing = Billing()
    billing.test_mode = True
    billing.verifier = StripeBillingClient(
        secret_key="sk_test_example",
        webhook_secret="whsec_test",
        wall_clock=lambda: 1000,
    )
    monkeypatch.setattr(billing, "secret_key", "sk_test_example", raising=False)
    current = billing.subscriptions["sub_1"]
    current.update(
        livemode=False,
        metadata={},
        items={"data": [{"price": {"id": "price_discord"}}]},
    )
    async with web_client(receiver(account, billing, "/test", replay)) as client:

        await asyncio.wait_for(
            wait_for_tunnel(str(client.make_url("/test"))), timeout=3
        )
        output = capsys.readouterr()
        assert "Unsigned webhook correctly rejected" in output.out
        assert "Traceback" not in output.err
        assert "Error in observe payment replay" not in caplog.text

        async def payment(event_id, expected=200, signed=True):
            body, signature = signed_payload(
                {
                    "id": event_id,
                    "type": "invoice.paid",
                    "livemode": False,
                    "data": {"object": {"customer": "cus_1", "subscription": "sub_1"}},
                }
            )
            response = await client.post(
                "/test",
                data=body,
                headers={"Stripe-Signature": signature if signed else "invalid"},
            )
            assert response.status == expected, await response.text()

        await payment("evt_invalid", 400, signed=False)
        assert replay.payment is None
        await payment("evt_first", 503 if delayed else 200)
        assert replay.payment == "evt_first"
        await payment("evt_first", 503 if delayed else 200)
        assert not replay.confirmed.is_set()
        if delayed:
            assert "billing_processed_event_ids" not in account.state
            await payment("evt_active")
        current["status"] = "canceled"
        await payment("evt_other")
        verification = asyncio.create_task(replay.verify(account))
        await asyncio.sleep(0)
        assert replay.armed
        await payment("evt_other")
        assert not replay.confirmed.is_set()
        assert (await client.post("/test", json={})).status == 400
        before = dict(account.state)
        await payment("evt_first")
        assert replay.confirmed.is_set()
        await asyncio.wait_for(verification, timeout=3)
        if delayed:
            assert "evt_first" not in before["billing_processed_event_ids"]
            assert "evt_first" in account.state["billing_processed_event_ids"]
            assert account.state["subscription_status"] == "canceled"
        else:
            assert account.state == before


@pytest.mark.parametrize("immediate", [False, True])
@pytest.mark.skipif(
    not (Path(__file__).resolve().parents[2] / "scripts" / "run_stripe_rehearsal.py").is_file(),
    reason="Local rehearsal script is absent",
)
async def test_customer_portal_rehearsal(monkeypatch, immediate):
    """Only the simulated customer changes the plan or requests cancellation."""
    from unittest.mock import AsyncMock, Mock
    from scripts.run_stripe_rehearsal import MemoryAccount, exercise_portal

    account = MemoryAccount("cus_test")
    api = AsyncMock()
    clock = 0
    opened = []

    def open_portal(url):
        opened.append(url)
        return True

    def snapshot(*args):
        lower = clock >= 100 or (immediate and opened)
        return dict(
            id="sub_test",
            livemode=False,
            status="canceled" if clock >= 200 else "active",
            schedule="sched_test" if opened and clock < 100 else None,
            cancel_at=200 if len(opened) == 2 else None,
            items={
                "data": [
                    {
                        "price": {"id": "low" if lower else "high"},
                        "current_period_end": 200 if lower else 100,
                    }
                ]
            },
        )

    def post(path, fields):
        nonlocal clock
        if path.endswith("/advance"):
            clock = int(dict(fields)["frozen_time"])
        else:
            assert path == "/v1/subscriptions"
        current = snapshot()
        account.state.update(
            subscription_plan="phone" if clock < 100 else "discord",
            subscription_status=current["status"],
            stripe_subscription_id="sub_test",
            billing_livemode=False,
        )
        return current

    monkeypatch.setattr("webbrowser.open", Mock(side_effect=open_portal))
    api.create_portal_session.return_value = {"url": "https://billing.stripe.com/test"}
    api._post.side_effect = post
    api._get.side_effect = lambda path: {"status": "ready", "frozen_time": clock}
    api.retrieve_subscription.side_effect = snapshot
    if immediate:
        with pytest.raises(RuntimeError, match="before renewal"):
            await exercise_portal(api, account, "clock", "pm", "high", "low")
        assert clock == 0
    else:
        await exercise_portal(api, account, "clock", "pm", "high", "low")
        assert len(opened) == 2 and clock == 201
        assert account.state["subscription_status"] == "canceled"
