"""Verification code extraction resource."""

from __future__ import annotations

from typing import Any, Dict

from ..exceptions import NotFoundError, ValidationError
from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import VerificationCode

_SUPPORTED_SERVICES = frozenset(
    {
        "facebook",
        "twitter",
        "google",
        "icloud",
        "instagram",
        "tiktok",
        "discord",
        "linkedin",
    }
)


def _validate_service(service: str) -> None:
    if service not in _SUPPORTED_SERVICES:
        raise ValidationError(
            f"Unsupported service '{service}'. "
            f"Must be one of: {', '.join(sorted(_SUPPORTED_SERVICES))}"
        )


def _parse_code(data: Any) -> VerificationCode:
    """Parse verification code from API response.

    The API returns ``{status: "not_found", message: ...}`` with HTTP 200
    when no matching verification code exists.  This helper detects that
    case and raises ``NotFoundError`` so callers get a clear exception
    instead of a ``KeyError``.
    """
    if isinstance(data, dict) and data.get("status") == "not_found":
        msg: str = data.get("message", "No verification code found")
        raise NotFoundError(message=msg)

    return VerificationCode(
        code=data["code"],
        service=data["service"],
        email=data["email"],
        sender=data["from"],
        subject=data["subject"],
        date=data["date"],
    )


class VerificationResource:
    """Synchronous verification code operations."""

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def get_code(self, service: str, email: str) -> VerificationCode:
        """Extract a verification code from the latest service email.

        Args:
            service: The service name (e.g. ``"google"``, ``"discord"``).
                Supported values: facebook, twitter, google, icloud,
                instagram, tiktok, discord, linkedin.
            email: The email address to search.

        Returns:
            A ``VerificationCode`` with the extracted code and metadata.

        Raises:
            ValidationError: If *service* is not in the supported set.
            NotFoundError: If no matching verification code was found.
        """
        _validate_service(service)
        data = self._http.get(f"/api/regex/{service}", params={"email": email})
        return _parse_code(data)


class AsyncVerificationResource:
    """Asynchronous verification code operations."""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def get_code(self, service: str, email: str) -> VerificationCode:
        """Extract a verification code from the latest service email.

        Args:
            service: The service name (e.g. ``"google"``, ``"discord"``).
                Supported values: facebook, twitter, google, icloud,
                instagram, tiktok, discord, linkedin.
            email: The email address to search.

        Returns:
            A ``VerificationCode`` with the extracted code and metadata.

        Raises:
            ValidationError: If *service* is not in the supported set.
            NotFoundError: If no matching verification code was found.
        """
        _validate_service(service)
        data = await self._http.get(f"/api/regex/{service}", params={"email": email})
        return _parse_code(data)
