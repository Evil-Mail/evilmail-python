"""Temporary email resource."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import InboxMessage, Message, TempEmail, TempInbox


def _parse_temp_email(data: Dict[str, Any]) -> TempEmail:
    return TempEmail(
        email=data["email"],
        domain=data["domain"],
        session_token=data["sessionToken"],
        ttl_minutes=data["ttlMinutes"],
        expires_at=data["expiresAt"],
    )


def _parse_temp_inbox(data: Dict[str, Any]) -> TempInbox:
    messages: List[InboxMessage] = [
        InboxMessage(
            uid=m["uid"],
            sender=m["from"],
            subject=m["subject"],
            date=m["date"],
            seen=m["seen"],
        )
        for m in data.get("messages", [])
    ]
    return TempInbox(messages=messages)


def _parse_message(data: Dict[str, Any]) -> Message:
    return Message(
        uid=data["uid"],
        sender=data["from"],
        subject=data["subject"],
        text=data.get("text"),
        html=data.get("html"),
        date=data["date"],
        seen=data["seen"],
    )


class TempEmailResource:
    """Synchronous temporary email operations."""

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        domain: Optional[str] = None,
        ttl_minutes: Optional[int] = None,
    ) -> TempEmail:
        """Create a new temporary email address.

        Args:
            domain: Preferred domain for the temp address.
            ttl_minutes: Time-to-live in minutes before the address expires.

        Returns:
            A ``TempEmail`` with the address details and session token.
        """
        body: Dict[str, Any] = {}
        if domain is not None:
            body["domain"] = domain
        if ttl_minutes is not None:
            body["ttlMinutes"] = ttl_minutes
        data = self._http.post("/api/ext/temp-email", json=body)
        return _parse_temp_email(data)

    def get_inbox(self, token: str) -> TempInbox:
        """Retrieve the inbox for a temporary email by session token.

        Args:
            token: The ``session_token`` returned from ``create()``.

        Returns:
            A ``TempInbox`` containing the list of received messages.
        """
        data = self._http.get(f"/api/temp-email/{token}")
        return _parse_temp_inbox(data)

    def get_message(self, token: str, uid: int) -> Message:
        """Read the full content of a specific message in a temp email inbox.

        Args:
            token: The ``session_token`` returned from ``create()``.
            uid: The unique message identifier.

        Returns:
            A ``Message`` with full text and HTML body.
        """
        data = self._http.get(f"/api/ext/message/{uid}", params={"token": token})
        return _parse_message(data)

    def check_session(self, token: str) -> TempEmail:
        """Check the status of a temporary email session.

        Args:
            token: The ``session_token`` returned from ``create()``.

        Returns:
            A ``TempEmail`` with current session details (note: ``session_token``
            will be set to the provided *token* value).
        """
        data = self._http.get("/api/ext/temp-email", params={"token": token})
        return TempEmail(
            email=data["email"],
            domain=data["domain"],
            session_token=token,
            ttl_minutes=data["ttlMinutes"],
            expires_at=data["expiresAt"],
        )

    def delete(self, token: str) -> None:
        """Delete a temporary email session and its associated mailbox.

        Args:
            token: The ``session_token`` returned from ``create()``.
        """
        self._http.delete("/api/ext/temp-email", params={"token": token})


class AsyncTempEmailResource:
    """Asynchronous temporary email operations."""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        domain: Optional[str] = None,
        ttl_minutes: Optional[int] = None,
    ) -> TempEmail:
        """Create a new temporary email address.

        Args:
            domain: Preferred domain for the temp address.
            ttl_minutes: Time-to-live in minutes before the address expires.

        Returns:
            A ``TempEmail`` with the address details and session token.
        """
        body: Dict[str, Any] = {}
        if domain is not None:
            body["domain"] = domain
        if ttl_minutes is not None:
            body["ttlMinutes"] = ttl_minutes
        data = await self._http.post("/api/ext/temp-email", json=body)
        return _parse_temp_email(data)

    async def get_inbox(self, token: str) -> TempInbox:
        """Retrieve the inbox for a temporary email by session token.

        Args:
            token: The ``session_token`` returned from ``create()``.

        Returns:
            A ``TempInbox`` containing the list of received messages.
        """
        data = await self._http.get(f"/api/temp-email/{token}")
        return _parse_temp_inbox(data)

    async def get_message(self, token: str, uid: int) -> Message:
        """Read the full content of a specific message in a temp email inbox.

        Args:
            token: The ``session_token`` returned from ``create()``.
            uid: The unique message identifier.

        Returns:
            A ``Message`` with full text and HTML body.
        """
        data = await self._http.get(f"/api/ext/message/{uid}", params={"token": token})
        return _parse_message(data)

    async def check_session(self, token: str) -> TempEmail:
        """Check the status of a temporary email session.

        Args:
            token: The ``session_token`` returned from ``create()``.

        Returns:
            A ``TempEmail`` with current session details (note: ``session_token``
            will be set to the provided *token* value).
        """
        data = await self._http.get("/api/ext/temp-email", params={"token": token})
        return TempEmail(
            email=data["email"],
            domain=data["domain"],
            session_token=token,
            ttl_minutes=data["ttlMinutes"],
            expires_at=data["expiresAt"],
        )

    async def delete(self, token: str) -> None:
        """Delete a temporary email session and its associated mailbox.

        Args:
            token: The ``session_token`` returned from ``create()``.
        """
        await self._http.delete("/api/ext/temp-email", params={"token": token})
