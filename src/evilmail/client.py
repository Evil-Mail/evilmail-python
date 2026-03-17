"""Synchronous EvilMail client."""

from __future__ import annotations

from .http import SyncHTTPClient, _DEFAULT_BASE_URL, _DEFAULT_TIMEOUT
from .resources.accounts import AccountsResource
from .resources.domains import DomainsResource
from .resources.inbox import InboxResource
from .resources.random_email import RandomEmailResource
from .resources.temp_email import TempEmailResource
from .resources.verification import VerificationResource


class EvilMail:
    """Synchronous client for the EvilMail API.

    Usage::

        client = EvilMail("your-api-key")
        accounts = client.accounts.list()
        client.close()

    Or as a context manager::

        with EvilMail("your-api-key") as client:
            accounts = client.accounts.list()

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
        self._http = SyncHTTPClient(api_key=api_key, base_url=base_url, timeout=timeout)

        self.temp_email = TempEmailResource(self._http)
        self.accounts = AccountsResource(self._http)
        self.inbox = InboxResource(self._http)
        self.verification = VerificationResource(self._http)
        self.random_email = RandomEmailResource(self._http)
        self.domains = DomainsResource(self._http)

    # -- context manager ----------------------------------------------------

    def __enter__(self) -> EvilMail:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    # -- lifecycle ----------------------------------------------------------

    def close(self) -> None:
        """Release underlying HTTP resources."""
        self._http.close()
