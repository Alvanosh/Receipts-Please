# Receipts Please — Organizer Package

## Local full-stack run

```bash
cp .env.example .env
docker compose up --build
```

InvoiceHub is available at `http://localhost:5000`. The internal vault is attached only to the private Docker network and does not publish port 9000. The seeded demo login is `demo@invoicehub.test` / `receipt123`.

The intended flag is `OXCODE{RECEIPTS_PLEASE_INTERNAL_ARCHIVE}`. Change `CTF_FLAG` in `.env` before the event.

## Render deployment

The included `render.yaml` describes two services: the public InvoiceHub web service and a private archive-vault service. Set `CTF_FLAG` on the private service. Confirm both services share a private network and that the vault is not publicly exposed. Render's private service hostname must be discoverable to the challenge's intended redirect chain; update the private target in the redirect walkthrough if your Render service naming differs.

## Important

This application intentionally contains exploitable authorization and SSRF flaws. Deploy only as an isolated CTF target. Do not use real customer data, production secrets, or privileged network access.
