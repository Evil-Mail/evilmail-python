"""Asynchronous usage of the EvilMail SDK."""

import asyncio

from evilmail import AsyncEvilMail, EvilMailError

API_KEY = "your-api-key"


async def main() -> None:
    async with AsyncEvilMail(API_KEY) as client:

        # -- Temporary email --------------------------------------------------
        temp = await client.temp_email.create(ttl_minutes=30)
        print(f"Temp email: {temp.email}")

        # -- Accounts ---------------------------------------------------------
        accounts = await client.accounts.list()
        print(f"Total accounts: {len(accounts)}")

        # -- Inbox ------------------------------------------------------------
        email = "hello@mydomain.com"
        messages = await client.inbox.list(email)
        print(f"Inbox has {len(messages)} message(s)")

        # -- Verification code ------------------------------------------------
        try:
            code = await client.verification.get_code("discord", email)
            print(f"Discord code: {code.code}")
        except EvilMailError as exc:
            print(f"No code found: {exc}")

        # -- Domains ----------------------------------------------------------
        domains = await client.domains.list()
        print(f"Available free domains: {domains.free}")

        # -- Batch random emails ----------------------------------------------
        batch = await client.random_email.create_batch(
            "evilmail.pro", count=5, password_length=20
        )
        for entry in batch.emails:
            print(f"  {entry.email}: {entry.password}")


if __name__ == "__main__":
    asyncio.run(main())
