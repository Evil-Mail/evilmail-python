"""EvilMail Python SDK — Official client library for the EvilMail API."""

from .async_client import AsyncEvilMail
from .client import EvilMail
from .exceptions import (
    APIError,
    AuthenticationError,
    ConnectionError,
    EvilMailError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
    TimeoutError,
    ValidationError,
)
from .models import (
    Account,
    CreatedAccount,
    DeleteResult,
    Domains,
    InboxMessage,
    Message,
    RandomEmailBatch,
    RandomEmailEntry,
    RandomEmailPreview,
    TempEmail,
    TempInbox,
    VerificationCode,
)

__all__ = [
    # Clients
    "EvilMail",
    "AsyncEvilMail",
    # Models
    "Account",
    "CreatedAccount",
    "DeleteResult",
    "Domains",
    "InboxMessage",
    "Message",
    "RandomEmailBatch",
    "RandomEmailEntry",
    "RandomEmailPreview",
    "TempEmail",
    "TempInbox",
    "VerificationCode",
    # Exceptions
    "EvilMailError",
    "APIError",
    "AuthenticationError",
    "ForbiddenError",
    "NotFoundError",
    "RateLimitError",
    "ServerError",
    "ConnectionError",
    "TimeoutError",
    "ValidationError",
]

__version__ = "1.0.0"
