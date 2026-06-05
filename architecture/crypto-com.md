# Crypto.com APP API (`wapi.crypto.com`)

*Last verified: 2026-05-31*

Crypto.com's *partner-app* API used by the `crypto-com-app` skill. Not to be confused with the public Crypto.com Exchange API (`api.crypto.com/exchange/v{1,2}/`), which uses a completely different host, signing scheme, and key format.

**Status:** Working as of 2026-05-31 (live-probed during task #709 Phase 1.5).
**Access:** Public internet (no Tailscale or loopback gating).
**Onboarding flow:** Crypto.com mobile app → "trade with openclaw" / partner-API onboarding → mints a `{api_key, api_secret}` pair. There is no self-service portal for managing scopes — the key is partner-bound at issuance.
**Auth:** HMAC-SHA256 signature in headers (NOT `Authorization: Bearer`, NOT the Exchange API's body-embedded `sig` field).
**API base:** `https://wapi.crypto.com`
**Skill:** `crypto-com-app` (workspace skill, see `skills/crypto-com-app/SKILL.md`).

---

## Auth scheme

For every request, build these headers:

| Header | Value |
|---|---|
| `Cdc-Api-Key` | The API key (32-char string). |
| `Cdc-Api-Timestamp` | `Date.now().toString()` — current Unix time in *milliseconds*. |
| `Cdc-Api-Signature` | `base64(HMAC-SHA256(api_secret, signPayload))` |
| `Content-Type` | `application/json` (for POST/PUT with body). |
| `User-Agent` | Any descriptive string; the skill uses `Node/${process.version} ${os.platform()}/${os.release()}-cdc-clawbot/1.0`. |

The sign payload is the string concatenation:

```
timestamp_ms + METHOD_UPPERCASE + path_without_query + body_json_or_empty_string
```

Notes:
- The path for signing must EXCLUDE query string (sign before adding `?currency=...`).
- Body is JSON-stringified or empty string if no body.
- HMAC output is base64-encoded, not hex.

Reference implementation: `skills/crypto-com-app/scripts/lib/api.ts` (function `getSignedHeaders`).

**Never call this API directly with `curl`/`fetch` from agent sessions.** Always invoke through the skill's TypeScript scripts (`npx tsx scripts/<area>.ts <command>`) — they handle the signing, error mapping, and structured output. Manual curl probes WILL fail with `401 Authentication failure` even with the right credentials because reconstructing the sign payload by hand is error-prone.

---

## 1Password storage

| Field | Content |
|---|---|
| Item ID | `op://Personal - Safe/3athtcvmya4nx5avlg3qwinyka` |
| Title | Crypto.com APP API Key (Agent Copy) |
| Category | API_CREDENTIAL |
| `credential` | API key (32 chars) → env `CDC_API_KEY` |
| `Secret Key` | API secret (44 chars) → env `CDC_API_SECRET` |

To export to skill env:

```bash
export CDC_API_KEY="$(op item get 3athtcvmya4nx5avlg3qwinyka --vault 'Personal - Safe' --fields label=credential --reveal)"
export CDC_API_SECRET="$(op item get 3athtcvmya4nx5avlg3qwinyka --vault 'Personal - Safe' --fields 'label=Secret Key' --reveal)"
```

Or use `.env.op` ref + `op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/<area>.ts <command>` (standard injection pattern).

---

## Live-probed scope (2026-05-31)

| Capability | Result |
|---|---|
| Read account balances (`/v1/...` via `account.ts balances all`) | ✅ Returns full crypto wallet visibility (per-currency `balance`, `native_balance`, `available`) |
| Read trading-limit (`account.ts trading-limit`) | ✅ Returns `{used, limit, remaining, currency}` — weekly USD limit |
| Search coins / get prices (`coins.ts search '<json>'`) | ✅ Read-only market data |
| Trade execution (`trade.ts ...`) | Supported by API surface; gated at app-side by Crypto.com policy. |
| Cash deposits / payment networks (`fiat.ts ...`) | Supported. |
| Withdrawals (`fiat.ts create-withdrawal-order`) | Supported by API surface, **but gated by TOTP at runtime** — the skill calls `promptTotp()` interactively. Headless / agent-driven withdrawals are NOT possible without a TOTP input. |

**Key scope vs runtime safety:** The API key does NOT have separate read-only vs trade vs withdraw scopes — it's a single partner-bound credential with broad capability. The *withdraw safety net* is the TOTP requirement at the runtime layer, not a key-level scope restriction. Practical defense-in-depth is "TOTP code required for funds-moving operations," not "the API key cannot initiate withdrawals."

If `architecture/crypto-setup.md` (planned for task #685) gets written, it should consider whether to mint a separate trade-only key for agent-driven flows when Crypto.com supports per-scope keys (current understanding: they don't).

---

## Common commands

```bash
# Set env first (see § "1Password storage")
export CDC_API_KEY=... CDC_API_SECRET=...
cd ~/.openclaw/workspace/skills/crypto-com-app

# Account
npx tsx scripts/account.ts balances all          # all balances, filtered to non-zero
npx tsx scripts/account.ts balances fiat         # fiat only
npx tsx scripts/account.ts balances crypto       # crypto only
npx tsx scripts/account.ts balance BTC           # single token
npx tsx scripts/account.ts trading-limit         # weekly limit
npx tsx scripts/account.ts resolve-source purchase   # find funded wallets
npx tsx scripts/account.ts revoke-key            # ⚠️ KILL SWITCH — revokes the API key

# Coins
npx tsx scripts/coins.ts search '{"keyword":"BTC"}'

# Fiat (deposits/withdrawals)
npx tsx scripts/fiat.ts discover                                   # what fiat ccys do you have
npx tsx scripts/fiat.ts deposit-methods USD sepa                   # how to deposit
npx tsx scripts/fiat.ts withdrawal-details USD iban                # withdraw payment networks
npx tsx scripts/fiat.ts create-withdrawal-order '{...}'            # ⚠️ prompts for TOTP

# Trade
npx tsx scripts/trade.ts quote '{"side":"buy","from":"USD","to":"BTC","amount":"100"}'
npx tsx scripts/trade.ts confirm '<quotation_id>'
```

See `skills/crypto-com-app/SKILL.md` for the canonical command reference (this file is just the architecture context — what the API actually IS).

---

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| HTTP 401 `Authentication failure` | Wrong host (`api.crypto.com` instead of `wapi.crypto.com`), or wrong signing scheme (Bearer token, Exchange-API body sig), or wrong sign payload assembly | Always go through the skill's TS scripts. Don't write your own curl probes. |
| HTTP 500 from a read endpoint | Server-side hiccup; transient | Retry once; if persistent, surface to Minh. |
| `INVALID_ARGS` from a script | Wrong CLI args | Run the script with no args to see usage. |
| `invalid_scope` (per `references/errors.md`) | Account-level scope mismatch (rare for the partner-app surface) | Re-onboard via Crypto.com app → partner integrations. |
| `RATE_LIMITED` (HTTP 429) | Hit per-minute quota | Wait 60s, retry. |

---

## History

- 2026-05-31 (task #709 Phase 1.5): API surface identified definitively. Earlier probes against `api.crypto.com/exchange/v{1,2}/` 401'd because that's the wrong API entirely. Confirmed `wapi.crypto.com` + HMAC-SHA256-via-headers + skill's TS scripts is the real path. Documented here so future agents don't repeat the probe-the-wrong-API confusion.
- 2026-05-21 (task #685 round 1): Initial CDC integration; "trade with openclaw" onboarding completed. Used for the first crypto buy round (SGD → USDC → Arbitrum → HL flow). Round 2 + agentic harness scoped under #685.

---

## Cross-refs

- `skills/crypto-com-app/SKILL.md` — canonical command reference and detailed how-to
- `skills/crypto-com-app/scripts/lib/api.ts` — auth scheme implementation
- `skills/crypto-com-app/references/errors.md` — error code reference
- `hive/finance/investments/` — current crypto portfolio state
- Task #685 — agentic crypto trading harness build-out + `architecture/crypto-setup.md` write
