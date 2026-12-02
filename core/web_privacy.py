"""Authenticated self-service controls for saved conversational memory."""

import asyncio

from aiohttp import web

from core.error_handling import handle_errors
from core.response_tracking import (
    clear_chat_memory,
    list_chat_memory,
    update_chat_memory,
)
from core.user_lifecycle import is_user_deleted, user_lifecycle_lock


@handle_errors("running a privacy action under the account lock", default_return=False)
def _under_user_lock(user_id, operation):
    """Run one synchronous privacy transaction without blocking the gateway loop."""
    with user_lifecycle_lock(user_id):
        return operation()


@handle_errors("clearing account conversation memory", default_return=False)
def _clear_account_conversation(user_id):
    """Clear canonical chat history and its website transcript copy."""
    from communication.communication_channels.website.inbox import clear_website_chat_turns

    chat_cleared = clear_chat_memory(user_id)
    transcript_cleared = clear_website_chat_turns(user_id)
    return chat_cleared and transcript_cleared


class WebPrivacyRoutes:
    """Expose only the signed-in account's saved conversation and controls."""

    @handle_errors("initializing website privacy routes", user_friendly=False, re_raise=True)
    def __init__(self, gateway):
        self.gateway = gateway

    @handle_errors("paging website conversation memory", user_friendly=False, re_raise=True)
    async def _page(self, user_id, offset=0, limit=25):
        """Return one bounded page while hashing the complete saved history."""
        snapshot = await asyncio.to_thread(list_chat_memory, user_id)
        items = snapshot["items"]
        return {
            **snapshot,
            "items": items[offset : offset + limit],
            "offset": offset,
            "limit": limit,
            "total": len(items),
        }

    # ERROR_HANDLING_EXCLUDE: Route errors are translated by gateway middleware.
    async def memory(self, request):
        """Read or mutate one account's persistent conversational memory."""
        user_id, _ = await self.gateway.authenticated_account(request)
        if request.method == "GET":
            try:
                offset = int(request.query.get("offset", "0"))
                limit = int(request.query.get("limit", "25"))
            except ValueError:
                raise web.HTTPBadRequest(text="Choose a valid conversation-history page.") from None
            if offset < 0 or offset > 1_000_000 or not 1 <= limit <= 100:
                raise web.HTTPBadRequest(text="Choose a valid conversation-history page.")
            return web.json_response(await self._page(user_id, offset, limit))

        data = await self.gateway.body(request)
        action = data.get("action")
        revision = data.get("revision")
        if not isinstance(revision, str) or len(revision) != 64:
            raise web.HTTPBadRequest(text="Reload conversation memory before changing it.")

        if action == "set_enabled" and set(data) == {"action", "enabled", "revision"}:
            if type(data["enabled"]) is not bool:
                raise web.HTTPBadRequest(text="Choose whether MHM may save conversation history.")

            @handle_errors("saving conversation memory setting", default_return=False)
            def save_setting():
                """Save the choice and, when disabling, erase old conversation text."""
                if is_user_deleted(user_id):
                    return False
                current = list_chat_memory(user_id)
                if current["revision"] != revision:
                    return None
                documents = self.gateway.accounts.documents(user_id)
                preferences = dict(documents.get("preferences") or {})
                preferences["conversation_memory_enabled"] = data["enabled"]
                saved = self.gateway.accounts.save_settings(
                    user_id, {"preferences": preferences}
                )
                if not saved:
                    return False
                return data["enabled"] or _clear_account_conversation(user_id)

            result = await asyncio.to_thread(
                _under_user_lock, user_id, save_setting
            )
            if result is None:
                raise web.HTTPConflict(text="Conversation memory changed. Reload it before saving.")
            if not result:
                raise web.HTTPServiceUnavailable(
                    text="MHM could not confirm the memory setting and history cleanup. Keep saving off and reload before trying again."
                )
            return web.json_response(await self._page(user_id))

        if action == "clear" and set(data) == {"action", "revision"}:
            @handle_errors("clearing conversation memory", default_return=False)
            def clear():
                """Clear only if the user's current history matches the page revision."""
                current = list_chat_memory(user_id)
                if current["revision"] != revision:
                    return None
                return _clear_account_conversation(user_id)

            result = await asyncio.to_thread(_under_user_lock, user_id, clear)
            if result is None:
                raise web.HTTPConflict(text="Conversation memory changed. Reload it before clearing.")
            if not result:
                raise web.HTTPServiceUnavailable(
                    text="MHM could not confirm that saved conversation history was cleared. Reload and try again."
                )
            return web.json_response(await self._page(user_id))

        if action in {"edit", "delete"}:
            required = (
                {"action", "revision", "interaction_id", "user_message", "ai_response"}
                if action == "edit"
                else {"action", "revision", "interaction_id"}
            )
            if set(data) != required:
                raise web.HTTPBadRequest(text="Choose a saved conversation entry to change.")
            interaction_id = data.get("interaction_id")
            if not isinstance(interaction_id, str) or not 1 <= len(interaction_id) <= 100:
                raise web.HTTPBadRequest(text="Choose a valid saved conversation entry.")
            @handle_errors("editing conversation memory", default_return=False)
            def edit():
                """Apply a revision-checked edit or deletion under the account lock."""
                current = list_chat_memory(user_id)
                if current["revision"] != revision:
                    return None
                from communication.communication_channels.website.inbox import clear_website_chat_turns

                if not clear_website_chat_turns(user_id):
                    return False
                return update_chat_memory(
                    user_id,
                    interaction_id,
                    revision=revision,
                    user_message=data.get("user_message") if action == "edit" else None,
                    ai_response=data.get("ai_response") if action == "edit" else None,
                    delete=action == "delete",
                )
            result = await asyncio.to_thread(_under_user_lock, user_id, edit)
            if result is None:
                raise web.HTTPConflict(
                    text="MHM could not apply that change because the entry changed or the text was invalid. Reload conversation memory and try again."
                )
            if result is False:
                raise web.HTTPServiceUnavailable(
                    text="MHM could not refresh the website conversation copy. No memory edit was confirmed."
                )
            return web.json_response(await self._page(user_id))

        raise web.HTTPBadRequest(text="Choose a valid conversation-memory action.")


@handle_errors("registering website privacy routes", user_friendly=False, re_raise=True)
def register_privacy_routes(app, gateway):
    """Register the authenticated conversation-memory endpoint."""
    routes = WebPrivacyRoutes(gateway)
    app.router.add_get("/api/privacy/memory", routes.memory)
    app.router.add_post("/api/privacy/memory", routes.memory)
