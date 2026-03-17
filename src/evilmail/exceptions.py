"""Exception hierarchy for the EvilMail SDK."""

from __future__ import annotations

from typing import Any, Optional


class EvilMailError(Exception):
    """Base exception for all EvilMail SDK errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class APIError(EvilMailError):
    """Raised when the EvilMail API returns an error response."""

    def __init__(
        self,
        message: str,
        status_code: int,
        response_body: Optional[Any] = None,
    ) -> None:
        self.status_code = status_code
        self.response_body = response_body
        super().__init__(message)

    def __str__(self) -> str:
        return f"[HTTP {self.status_code}] {self.message}"


class AuthenticationError(APIError):
    """Raised on 401 Unauthorized responses."""

    def __init__(
        self,
        message: str = "Invalid or missing API key",
        response_body: Optional[Any] = None,
    ) -> None:
        super().__init__(message=message, status_code=401, response_body=response_body)


class ForbiddenError(APIError):
    """Raised on 403 Forbidden responses."""

    def __init__(
        self,
        message: str = "Access denied",
        response_body: Optional[Any] = None,
    ) -> None:
        super().__init__(message=message, status_code=403, response_body=response_body)


class NotFoundError(APIError):
    """Raised on 404 Not Found responses."""

    def __init__(
        self,
        message: str = "Resource not found",
        response_body: Optional[Any] = None,
    ) -> None:
        super().__init__(message=message, status_code=404, response_body=response_body)


class RateLimitError(APIError):
    """Raised on 429 Too Many Requests responses."""

    def __init__(
        self,
        message: str = "Rate limit exceeded",
        response_body: Optional[Any] = None,
    ) -> None:
        super().__init__(message=message, status_code=429, response_body=response_body)


class ServerError(APIError):
    """Raised on 5xx server error responses."""

    def __init__(
        self,
        message: str = "Internal server error",
        status_code: int = 500,
        response_body: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=message, status_code=status_code, response_body=response_body
        )


class ConnectionError(EvilMailError):
    """Raised when a connection to the API cannot be established."""

    def __init__(self, message: str = "Failed to connect to EvilMail API") -> None:
        super().__init__(message)


class TimeoutError(EvilMailError):
    """Raised when a request to the API times out."""

    def __init__(self, message: str = "Request to EvilMail API timed out") -> None:
        super().__init__(message)


class ValidationError(EvilMailError):
    """Raised when request parameters fail local validation."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
