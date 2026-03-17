"""Basic synchronous usage of the EvilMail SDK."""

from evilmail import EvilMail, EvilMailError

API_KEY = "your-api-key"


def main() -> None:
    with EvilMail(API_KEY) as client:

        # -- Temporary email --------------------------------------------------
        temp = client.temp_email.create(domain="evilmail.pro", ttl_minutes=60)
        print(f"Temp email: {temp.email} (expires {temp.expires_at})")

        inbox = client.temp_email.get_inbox(temp.session_token)
        print(f"Temp inbox has {len(inbox.messages)} message(s)")

        # -- Accounts ---------------------------------------------------------
        accounts = client.accounts.list()
        for acct in accounts:
            print(f"  {acct.email} ({acct.domain})")

        # -- Inbox & messages -------------------------------------------------
        email = "hello@mydomain.com"
        messages = client.inbox.list(email)
        for msg in messages:
            print(f"  [{msg.uid}] {msg.sender}: {msg.subject}")

        if messages:
            full = client.inbox.get_message(messages[0].uid, email)
            print(f"  Body preview: {(full.text or '')[:120]}")

        # -- Verification codes -----------------------------------------------
        try:
            code = client.verification.get_code("google", email)
            print(f"Google code: {code.code}")
        except EvilMailError as exc:
            print(f"No code found: {exc}")

        # -- Random email -----------------------------------------------------
        preview = client.random_email.preview()
        print(f"Random preview: {preview.email} / {preview.password}")

        batch = client.random_email.create_batch("evilmail.pro", count=3, password_length=16)
        for entry in batch.emails:
            print(f"  Created: {entry.email}")

        # -- Domains ----------------------------------------------------------
        domains = client.domains.list()
        print(f"Free domains: {domains.free}")
        print(f"Premium domains: {domains.premium}")


if __name__ == "__main__":
    main()
