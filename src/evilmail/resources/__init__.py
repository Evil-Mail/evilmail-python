"""Resource modules for each API area."""

from .accounts import AccountsResource, AsyncAccountsResource
from .domains import AsyncDomainsResource, DomainsResource
from .inbox import AsyncInboxResource, InboxResource
from .random_email import AsyncRandomEmailResource, RandomEmailResource
from .temp_email import AsyncTempEmailResource, TempEmailResource
from .verification import AsyncVerificationResource, VerificationResource

__all__ = [
    "AccountsResource",
    "AsyncAccountsResource",
    "DomainsResource",
    "AsyncDomainsResource",
    "InboxResource",
    "AsyncInboxResource",
    "RandomEmailResource",
    "AsyncRandomEmailResource",
    "TempEmailResource",
    "AsyncTempEmailResource",
    "VerificationResource",
    "AsyncVerificationResource",
]
