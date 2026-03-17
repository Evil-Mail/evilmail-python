"""Random email generation resource."""

from __future__ import annotations

from typing import Any, Dict, Optional

from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import RandomEmailBatch, RandomEmailEntry, RandomEmailPreview


def _parse_preview(data: Dict[str, Any]) -> RandomEmailPreview:
    return RandomEmailPreview(
        username=data["username"],
        email=data["email"],
        password=data["password"],
        domain=data.get("domain", ""),
    )


def _parse_batch(data: Dict[str, Any]) -> RandomEmailBatch:
    entries = [
        RandomEmailEntry(email=e["email"], password=e["password"])
        for e in data.get("emails", [])
    ]
    return RandomEmailBatch(count=data["count"], emails=entries)


class RandomEmailResource:
    """Synchronous random email operations."""

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def preview(self) -> RandomEmailPreview:
        """Preview a randomly generated email address without creating it.

        Returns:
            A ``RandomEmailPreview`` with the generated credentials.
        """
        data = self._http.get("/api/random-email")
        return _parse_preview(data)

    def create_batch(
        self,
        domain: str,
        *,
        count: Optional[int] = None,
        password_length: Optional[int] = None,
    ) -> RandomEmailBatch:
        """Create a batch of random email accounts.

        Args:
            domain: Domain to use for the new accounts.
            count: Number of accounts to create (server default if omitted).
            password_length: Length of generated passwords (server default if omitted).

        Returns:
            A ``RandomEmailBatch`` with the created accounts.
        """
        body: Dict[str, Any] = {"domain": domain}
        if count is not None:
            body["count"] = count
        if password_length is not None:
            body["passwordLength"] = password_length
        data = self._http.post("/api/random-email", json=body)
        return _parse_batch(data)


class AsyncRandomEmailResource:
    """Asynchronous random email operations."""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def preview(self) -> RandomEmailPreview:
        """Preview a randomly generated email address without creating it.

        Returns:
            A ``RandomEmailPreview`` with the generated credentials.
        """
        data = await self._http.get("/api/random-email")
        return _parse_preview(data)

    async def create_batch(
        self,
        domain: str,
        *,
        count: Optional[int] = None,
        password_length: Optional[int] = None,
    ) -> RandomEmailBatch:
        """Create a batch of random email accounts.

        Args:
            domain: Domain to use for the new accounts.
            count: Number of accounts to create (server default if omitted).
            password_length: Length of generated passwords (server default if omitted).

        Returns:
            A ``RandomEmailBatch`` with the created accounts.
        """
        body: Dict[str, Any] = {"domain": domain}
        if count is not None:
            body["count"] = count
        if password_length is not None:
            body["passwordLength"] = password_length
        data = await self._http.post("/api/random-email", json=body)
        return _parse_batch(data)
