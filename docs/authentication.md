# Authentication

HENMESH uses **API key** authentication only (`hmsh_…`).

Headers sent by the official SDK:

- `Authorization: Bearer <key>`
- Product-specific client version header

Obtain keys from https://hendoi.com → product Developers panel.

Never commit `.env`. Use CI secrets for live smoke tests (`LIVE_API=1`).
