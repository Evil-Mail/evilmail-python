"""Inbox and message resource."""

from __future__ import annotations

from typing import Any, Dict, List

from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import InboxMessage, Message


def _parse_inbox(data: Any) -> List[InboxMessage]:
    return [
        InboxMessage(
            uid=m["uid"],
            sender=m["from"],
            subject=m["subject"],
            date=m["date"],
            seen=m["seen"],
        )
        for m in data
    ]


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


class InboxResource:
    """Synchronous inbox and message operations.

    Operates on email accounts owned by the authenticated customer
    via the ``/api/ext/accounts/`` endpoints.
    """

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def list(self, email: str) -> List[InboxMessage]:
        """List all messages in an account's inbox.

        Args:
            email: The email address whose inbox to retrieve.

        Returns:
            A list of ``InboxMessage`` summaries.
        """
        data = self._http.get("/api/ext/accounts/inbox", params={"email": email})
        return _parse_inbox(data)

    def get_message(self, uid: int, email: str) -> Message:
        """Read the full content of a specific message.

        Args:
            uid: The unique message identifier.
            email: The email address owning the message.

        Returns:
            A ``Message`` with full text and HTML body.
        """
        data = self._http.get(f"/api/ext/accounts/message/{uid}", params={"email": email})
        return _parse_message(data)


class AsyncInboxResource:
    """Asynchronous inbox and message operations.

    Operates on email accounts owned by the authenticated customer
    via the ``/api/ext/accounts/`` endpoints.
    """

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, email: str) -> List[InboxMessage]:
        """List all messages in an account's inbox.

        Args:
            email: The email address whose inbox to retrieve.

        Returns:
            A list of ``InboxMessage`` summaries.
        """
        data = await self._http.get("/api/ext/accounts/inbox", params={"email": email})
        return _parse_inbox(data)

    async def get_message(self, uid: int, email: str) -> Message:
        """Read the full content of a specific message.

        Args:
            uid: The unique message identifier.
            email: The email address owning the message.

        Returns:
            A ``Message`` with full text and HTML body.
        """
        data = await self._http.get(
            f"/api/ext/accounts/message/{uid}", params={"email": email}
        )
        return _parse_message(data)
