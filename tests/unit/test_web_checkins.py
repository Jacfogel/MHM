"""Website check-in answers use the same flow as Discord and email."""

from types import SimpleNamespace

import pytest
import pytest_asyncio
from aiohttp import CookieJar

from communication.message_processing.flows.flow_constants import FLOW_CHECKIN
from core.error_handling import ValidationError, error_handler
from core.web_account_service import create_web_app
from core.web_checkins import WebCheckinRoutes, register_checkin_routes
from tests.unit.test_web_account_service import web_client

pytestmark = [pytest.mark.unit, pytest.mark.checkins, pytest.mark.asyncio]
ORIGIN = "http://localhost:8080"


async def test_checkin_route_initialization_reports_and_reraises_errors(monkeypatch):
    calls = []
    monkeypatch.setattr(
        error_handler,
        "handle_error",
        lambda error, context, operation, user_friendly=True: calls.append(
            (error, operation, user_friendly)
        )
        or False,
    )

    class BrokenCheckinRoutes(WebCheckinRoutes):
        def __setattr__(self, _name, _value):
            raise RuntimeError("cannot initialize routes")

    with pytest.raises(RuntimeError, match="cannot initialize routes"):
        BrokenCheckinRoutes(object())

    assert len(calls) == 1
    assert calls[0][1:] == ("initializing website check-in routes", False)


async def test_checkin_route_registration_reports_and_reraises_errors(monkeypatch):
    calls = []
    monkeypatch.setattr(
        error_handler,
        "handle_error",
        lambda error, context, operation, user_friendly=True: calls.append(
            (error, operation, user_friendly)
        )
        or False,
    )

    class BrokenRouter:
        def add_get(self, *_args, **_kwargs):
            raise RuntimeError("cannot register routes")

    app = SimpleNamespace(router=BrokenRouter())
    with pytest.raises(RuntimeError, match="cannot register routes"):
        register_checkin_routes(app, object())

    assert len(calls) == 1
    assert calls[0][1:] == ("registering website check-in routes", False)


class Accounts:
    def __init__(self):
        self.user = {"test_label": "river", "email": "river@example.com", "account_status": "active"}

    def by_email(self, email):
        return ("existing", self.user) if email.casefold() == self.user["email"] else None

    def email_exists(self, email):
        return email.casefold() == self.user["email"]

    def username_exists(self, username):
        return False

    def get(self, uid):
        return self.user


@pytest_asyncio.fixture
async def checkin_gateway(monkeypatch):
    import checkins.checkin_data_manager as checkin_data
    import checkins.checkin_service as checkin_service
    import communication.message_processing.conversation_flow_manager as flows

    state = {"prompt": None, "enabled": True, "completed_today": False}

    def start(_uid):
        state["prompt"] = {"message": "How is your mood?", "index": 1, "total": 2}
        return "Let's start: How is your mood?", False

    def answer(_uid, text):
        if state["prompt"] is None:
            return None
        if text == "/cancel":
            state["prompt"] = None
            return "Check-in canceled. You can start again anytime with /checkin", True
        if text == "skip":
            state["prompt"] = {"message": "How is your energy?", "index": 2, "total": 2}
            return "How is your energy?", False
        state["prompt"] = None
        return "Thanks for checking in.", True

    monkeypatch.setattr(flows.conversation_manager, "start_checkin", start)
    monkeypatch.setattr(flows.conversation_manager, "answer_active_checkin", answer)
    monkeypatch.setattr(flows.conversation_manager, "current_checkin_prompt", lambda _uid: state["prompt"])
    monkeypatch.setattr(checkin_data, "is_user_checkins_enabled", lambda _uid: state["enabled"])
    monkeypatch.setattr(
        checkin_service,
        "get_checkin_start_status",
        lambda _uid, **_kwargs: SimpleNamespace(
            enabled=state["enabled"],
            already_completed_today=state["completed_today"],
            last_checkin_timestamp="2026-09-23 08:00:00",
        ),
    )
    sent = []
    async with web_client(
        create_web_app(accounts=Accounts(), mailer=lambda email, code: sent.append(code), origin=ORIGIN, proxy_secret=""),
        cookie_jar=CookieJar(unsafe=True),
    ) as client:
        challenge = (await (await client.post(
            "/api/auth/request-code",
            json={"email": "river@example.com", "mode": "login"},
            headers={"Origin": ORIGIN},
        )).json())["challenge"]
        assert (await client.post(
            "/api/auth/verify",
            json={"challenge": challenge, "code": sent[-1]},
            headers={"Origin": ORIGIN},
        )).status == 200
        yield client, state


async def test_website_checkin_can_be_started_answered_skipped_and_canceled(checkin_gateway):
    client, state = checkin_gateway
    idle = await (await client.get("/api/checkins")).json()
    assert idle["enabled"] is True
    assert idle["active"] is False

    started = await client.post("/api/checkins", json={"action": "start"}, headers={"Origin": ORIGIN})
    assert started.status == 200
    started_body = await started.json()
    assert started_body["active"] is True
    assert started_body["index"] == 1
    assert "mood" in started_body["message"]

    skipped = await (await client.post("/api/checkins", json={"action": "skip"}, headers={"Origin": ORIGIN})).json()
    assert skipped["active"] is True
    assert skipped["message"] == "How is your energy?"
    assert skipped["index"] == 2

    answered = await (await client.post(
        "/api/checkins", json={"action": "answer", "answer": "4"}, headers={"Origin": ORIGIN}
    )).json()
    assert answered["completed"] is True
    assert answered["active"] is False
    assert "Thanks" in answered["message"]

    state["prompt"] = {"message": "How is your mood?", "index": 1, "total": 1}
    canceled = await (await client.post("/api/checkins", json={"action": "cancel"}, headers={"Origin": ORIGIN})).json()
    assert canceled["completed"] is True
    assert "canceled" in canceled["message"]
    assert (await client.post(
        "/api/checkins", json={"action": "answer", "answer": "4"}, headers={"Origin": ORIGIN}
    )).status == 400


async def test_website_checkin_respects_disabled_and_already_completed(checkin_gateway):
    client, state = checkin_gateway
    state["enabled"] = False
    disabled = await (await client.get("/api/checkins")).json()
    assert disabled["enabled"] is False
    assert "Account" in disabled["message"]
    assert (await client.post("/api/checkins", json={"action": "start"}, headers={"Origin": ORIGIN})).status == 200

    state["enabled"] = True
    state["completed_today"] = True
    done = await (await client.post("/api/checkins", json={"action": "start"}, headers={"Origin": ORIGIN})).json()
    assert done["completed_today"] is True
    assert done["active"] is False
    assert "already completed" in done["message"]
    assert (await client.post("/api/checkins", json={"action": "later"}, headers={"Origin": ORIGIN})).status == 400


async def test_logout_clears_an_open_website_checkin(checkin_gateway):
    from communication.message_processing.conversation_flow_manager import conversation_manager

    client, _state = checkin_gateway
    conversation_manager.user_states["existing"] = {
        "flow": FLOW_CHECKIN,
        "question_order": ["mood"],
        "current_question_index": 0,
        "data": {},
    }
    try:
        assert (await client.post("/api/auth/logout", json={}, headers={"Origin": ORIGIN})).status == 200
        assert "existing" not in conversation_manager.user_states
    finally:
        conversation_manager.user_states.pop("existing", None)


def test_current_checkin_prompt_drops_an_idle_checkin():
    from datetime import timedelta

    from communication.message_processing.conversation_flow_manager import conversation_manager
    from communication.message_processing.flows.flow_constants import CHECKIN_INACTIVITY_MINUTES
    from core.time_utilities import TIMESTAMP_FULL, format_timestamp, now_datetime_full

    user_id = "website-checkin-idle"
    past = format_timestamp(
        now_datetime_full() - timedelta(minutes=CHECKIN_INACTIVITY_MINUTES + 1),
        TIMESTAMP_FULL,
    )
    conversation_manager.user_states[user_id] = {
        "flow": FLOW_CHECKIN,
        "question_order": ["mood"],
        "current_question_index": 0,
        "data": {},
        "last_activity": past,
    }
    try:
        assert conversation_manager.current_checkin_prompt(user_id) is None
        assert user_id not in conversation_manager.user_states
    finally:
        conversation_manager.user_states.pop(user_id, None)


async def test_current_checkin_prompt_reads_the_open_question(monkeypatch):
    from communication.message_processing.conversation_flow_manager import conversation_manager

    user_id = "website-checkin-prompt"
    conversation_manager.user_states[user_id] = {
        "flow": FLOW_CHECKIN,
        "question_order": ["mood"],
        "current_question_index": 0,
        "data": {},
    }
    monkeypatch.setattr(
        conversation_manager,
        "_get_question_text",
        lambda key, data, uid: "How is your mood?",
    )
    try:
        assert conversation_manager.current_checkin_prompt(user_id) == {
            "message": "How is your mood?",
            "index": 1,
            "total": 1,
            "question_type": "scale_1_5",
        }
        conversation_manager.user_states.pop(user_id)
        assert conversation_manager.current_checkin_prompt(user_id) is None
    finally:
        conversation_manager.user_states.pop(user_id, None)


@pytest.fixture
def full_checkin_flow(monkeypatch):
    """Keep all form state in memory; completion never touches user files."""
    from communication.message_processing.flows.checkin_flow import CheckinFlowMixin
    from core.time_utilities import now_timestamp_full

    manager = CheckinFlowMixin()
    manager.user_states = {"form-user": {
        "flow": FLOW_CHECKIN, "question_order": ["mood", "ate_breakfast", "daily_reflection"],
        "current_question_index": 0, "data": {}, "started_at": now_timestamp_full(),
    }}
    monkeypatch.setattr(manager, "_expire_inactive_checkins", lambda _uid: None)
    saved = []

    def complete(uid, state):
        saved.append(state["data"].copy())
        manager.user_states.pop(uid)
        return "Saved.", True

    monkeypatch.setattr(manager, "_complete_checkin", complete)
    return manager, saved


def test_full_form_validates_all_answers_before_mutation(full_checkin_flow):
    manager, saved = full_checkin_flow
    snapshot = manager.current_checkin_form("form-user")
    assert [q["key"] for q in snapshot["questions"]] == ["mood", "ate_breakfast", "daily_reflection"]
    with pytest.raises(ValidationError):
        manager.submit_checkin_form("form-user", snapshot["revision"], {
            "mood": "4", "ate_breakfast": "invalid", "daily_reflection": None,
        })
    assert manager.user_states["form-user"]["data"] == {}
    assert saved == []


def test_full_form_rejects_stale_or_foreign_fields(full_checkin_flow):
    manager, saved = full_checkin_flow
    snapshot = manager.current_checkin_form("form-user")
    with pytest.raises(ValidationError):
        manager.submit_checkin_form("form-user", snapshot["revision"], {"other": "4"})
    manager.user_states["form-user"]["data"]["mood"] = 2
    with pytest.raises(ValidationError, match="changed"):
        manager.submit_checkin_form("form-user", snapshot["revision"], {
            "mood": "4", "ate_breakfast": "no", "daily_reflection": None,
        })
    assert saved == []


def test_full_form_saves_once_and_does_not_execute_written_commands(full_checkin_flow):
    manager, saved = full_checkin_flow
    snapshot = manager.current_checkin_form("form-user")
    answers = {"mood": "4", "ate_breakfast": "no", "daily_reflection": "/cancel"}
    assert manager.submit_checkin_form("form-user", snapshot["revision"], answers) == ("Saved.", True)
    assert saved == [{"mood": 4.0, "ate_breakfast": False, "daily_reflection": "/cancel"}]
    with pytest.raises(ValidationError):
        manager.submit_checkin_form("form-user", snapshot["revision"], answers)
    assert len(saved) == 1


def test_full_form_blank_answers_skip_and_preserve_prior_answers(full_checkin_flow):
    manager, saved = full_checkin_flow
    state = manager.user_states["form-user"]
    state["current_question_index"] = 1
    state["data"] = {"mood": 3.0}
    snapshot = manager.current_checkin_form("form-user")
    assert snapshot["answered"] == 1
    manager.submit_checkin_form("form-user", snapshot["revision"], {"ate_breakfast": None, "daily_reflection": " "})
    assert saved == [{"mood": 3.0, "ate_breakfast": "SKIPPED", "daily_reflection": "SKIPPED"}]


async def test_full_form_routes_use_authenticated_user_and_reject_disabled(monkeypatch):
    import json
    import checkins.checkin_data_manager as checkin_data
    from communication.message_processing.conversation_flow_manager import conversation_manager
    from aiohttp import web

    async def account(_request):
        return "form-owner", {}

    async def body(_request):
        return {"revision": "r1", "answers": {"mood": "4"}}

    calls = []
    monkeypatch.setattr(checkin_data, "is_user_checkins_enabled", lambda uid: uid == "form-owner")
    monkeypatch.setattr(conversation_manager, "current_checkin_form", lambda uid: {"revision": uid, "questions": []})
    monkeypatch.setattr(conversation_manager, "submit_checkin_form", lambda *args: calls.append(args) or ("Saved.", True))
    routes = WebCheckinRoutes(SimpleNamespace(authenticated_account=account, body=body))
    response = await routes.checkin_form_api(SimpleNamespace(method="GET"))
    assert response.text is not None
    assert json.loads(response.text)["revision"] == "form-owner"
    response = await routes.checkin_form_api(SimpleNamespace(method="POST"))
    assert response.text is not None
    assert json.loads(response.text)["completed"] is True
    assert calls == [("form-owner", "r1", {"mood": "4"})]
    monkeypatch.setattr(checkin_data, "is_user_checkins_enabled", lambda _uid: False)
    with pytest.raises(web.HTTPBadRequest):
        await routes.checkin_form_api(SimpleNamespace(method="POST"))
    assert len(calls) == 1


def test_full_form_storage_failure_retains_state_and_stable_retry_id(full_checkin_flow, monkeypatch):
    import checkins.checkin_data_manager as checkin_data
    from communication.message_processing.flows.checkin_flow import CheckinFlowMixin

    manager, _saved = full_checkin_flow
    monkeypatch.setattr(manager, "_complete_checkin", CheckinFlowMixin._complete_checkin.__get__(manager))
    monkeypatch.setattr(manager, "_save_user_states", lambda: None)
    monkeypatch.setattr(manager, "_generate_completion_message", lambda *_args: "Saved.")
    monkeypatch.setattr(manager, "_clear_flow_state", lambda uid, **_kwargs: manager.user_states.pop(uid))
    payloads = []

    def store(_uid, payload):
        payloads.append(payload)
        return len(payloads) > 1

    monkeypatch.setattr(checkin_data, "store_checkin_response", store)
    snapshot = manager.current_checkin_form("form-user")
    result = manager.submit_checkin_form("form-user", snapshot["revision"], {
        "mood": "4", "ate_breakfast": "no", "daily_reflection": None,
    })
    assert result[1] is False
    assert manager.user_states["form-user"]["data"]["mood"] == 4.0
    retry = manager.current_checkin_form("form-user")
    assert retry["questions"] == []
    assert manager.submit_checkin_form("form-user", retry["revision"], {})[1] is True
    assert payloads[0]["id"] == payloads[1]["id"]
