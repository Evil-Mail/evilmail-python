"""Asynchronous EvilMail client."""

from __future__ import annotations

from types import TracebackType
from typing import Optional, Type

from .http import AsyncHTTPClient, _DEFAULT_BASE_URL, _DEFAULT_TIMEOUT
from .resources.accounts import AsyncAccountsResource
from .resources.domains import AsyncDomainsResource
from .resources.inbox import AsyncInboxResource
from .resources.random_email import AsyncRandomEmailResource
from .resources.temp_email import AsyncTempEmailResource
from .resources.verification import AsyncVerificationResource


class AsyncEvilMail:
    """Asynchronous client for the EvilMail API.

    Usage::

        async with AsyncEvilMail("your-api-key") as client:
            accounts = await client.accounts.list()

    Args:
        api_key: Your EvilMail API key.
        base_url: Override the default API base URL.
        timeout: Request timeout in seconds (default 30).
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = _DEFAULT_BASE_URL,
        timeout: float = _DEFAULT_TIMEOUT,
    ) -> None:
        self._http = AsyncHTTPClient(api_key=api_key, base_url=base_url, timeout=timeout)

        self.temp_email = AsyncTempEmailResource(self._http)
        self.accounts = AsyncAccountsResource(self._http)
        self.inbox = AsyncInboxResource(self._http)
        self.verification = AsyncVerificationResource(self._http)
        self.random_email = AsyncRandomEmailResource(self._http)
        self.domains = AsyncDomainsResource(self._http)

    # -- async context manager ----------------------------------------------

    async def __aenter__(self) -> AsyncEvilMail:
        return self

    async def __aexit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc_val: Optional[BaseException],
        exc_tb: Optional[TracebackType],
    ) -> None:
        await self.close()

    # -- lifecycle ----------------------------------------------------------

    async def close(self) -> None:
        """Release underlying HTTP resources."""
        await self._http.close()
