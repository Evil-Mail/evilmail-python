"""Customer domains resource."""

from __future__ import annotations

from typing import Any, Dict

from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import Domains


def _parse_domains(data: Dict[str, Any]) -> Domains:
    return Domains(
        free=data.get("free", []),
        premium=data.get("premium", []),
        customer=data.get("customer", []),
        package_type=data.get("packageType"),
        authenticated=data.get("authenticated", False),
    )


class DomainsResource:
    """Synchronous domain listing operations."""

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def list(self) -> Domains:
        """Retrieve all available email domains.

        Returns:
            A ``Domains`` object with free, premium, and customer domain lists.
        """
        data = self._http.get("/api/ext/customer-domains")
        return _parse_domains(data)


class AsyncDomainsResource:
    """Asynchronous domain listing operations."""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self) -> Domains:
        """Retrieve all available email domains.

        Returns:
            A ``Domains`` object with free, premium, and customer domain lists.
        """
        data = await self._http.get("/api/ext/customer-domains")
        return _parse_domains(data)
