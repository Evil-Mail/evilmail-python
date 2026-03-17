"""Email accounts resource."""

from __future__ import annotations

from typing import Any, Dict, List, Sequence

from ..exceptions import ValidationError
from ..http import AsyncHTTPClient, SyncHTTPClient
from ..models import Account, CreatedAccount, DeleteResult


def _parse_accounts(data: Any) -> List[Account]:
    return [
        Account(
            email=item["email"],
            domain=item["domain"],
            created_at=item["createdAt"],
        )
        for item in data
    ]


def _parse_created(data: Dict[str, Any]) -> CreatedAccount:
    return CreatedAccount(email=data["email"])


def _parse_delete_result(data: Dict[str, Any]) -> DeleteResult:
    return DeleteResult(deleted_count=data["deletedCount"])


class AccountsResource:
    """Synchronous email account operations."""

    def __init__(self, http: SyncHTTPClient) -> None:
        self._http = http

    def list(self) -> List[Account]:
        """List all email accounts.

        Returns:
            A list of ``Account`` objects.
        """
        data = self._http.get("/api/accounts")
        return _parse_accounts(data)

    def create(self, email: str, password: str) -> CreatedAccount:
        """Create a new email account.

        Args:
            email: The desired email address.
            password: The account password.

        Returns:
            A ``CreatedAccount`` confirming the address.
        """
        data = self._http.post("/api/accounts", json={"email": email, "password": password})
        return _parse_created(data)

    def delete(self, emails: Sequence[str]) -> DeleteResult:
        """Delete one or more email accounts.

        Args:
            emails: Sequence of email addresses to delete.

        Returns:
            A ``DeleteResult`` with the number of deleted accounts.
        """
        if not emails:
            raise ValidationError("At least one email address is required")
        data = self._http.delete("/api/accounts", json={"emails": list(emails)})
        return _parse_delete_result(data)

    def change_password(self, email: str, new_password: str) -> None:
        """Change the password for an email account.

        Args:
            email: The email address whose password to change.
            new_password: The new password.
        """
        self._http.put(
            "/api/accounts/password",
            json={"email": email, "newPassword": new_password},
        )


class AsyncAccountsResource:
    """Asynchronous email account operations."""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self) -> List[Account]:
        """List all email accounts.

        Returns:
            A list of ``Account`` objects.
        """
        data = await self._http.get("/api/accounts")
        return _parse_accounts(data)

    async def create(self, email: str, password: str) -> CreatedAccount:
        """Create a new email account.

        Args:
            email: The desired email address.
            password: The account password.

        Returns:
            A ``CreatedAccount`` confirming the address.
        """
        data = await self._http.post(
            "/api/accounts", json={"email": email, "password": password}
        )
        return _parse_created(data)

    async def delete(self, emails: Sequence[str]) -> DeleteResult:
        """Delete one or more email accounts.

        Args:
            emails: Sequence of email addresses to delete.

        Returns:
            A ``DeleteResult`` with the number of deleted accounts.
        """
        if not emails:
            raise ValidationError("At least one email address is required")
        data = await self._http.delete("/api/accounts", json={"emails": list(emails)})
        return _parse_delete_result(data)

    async def change_password(self, email: str, new_password: str) -> None:
        """Change the password for an email account.

        Args:
            email: The email address whose password to change.
            new_password: The new password.
        """
        await self._http.put(
            "/api/accounts/password",
            json={"email": email, "newPassword": new_password},
        )
