# Task 00000682 — O-1 visa portal: retry application + log credentials

**Created:** 2026-05-20
**Due:** 2026-05-27 (1 week)
**Origin:** Slack #admin-and-travel thread — Minh filling out O-1 portal, hit error mid-form. Wants to retry in a week + ensure context is captured for re-attempts.

## Context

Filling out personal info on the O-1 visa application portal (likely Plymouth's or USCIS's beneficiary portal). The portal errored partway through. Pending fields confirmed during the session:

- **A-Number:** N/A. J-1 (Hume AI 2024) didn't generate one — only a SEVIS ID under State Dept. This O-1 is the first I-129, so the A# gets assigned at adjudication and will land on the I-797 approval. Write `N/A` until then.
- **Receipt Number:** `IOE8457308710` (per Lisa Wehden's "USCIS has received your case" email, 2026-02-06).
- **Address filed under:** `1 Lorong 5 Toa Payoh, Singapore 319458` (Gem Residences Tower 1). Postal 319458 is Block 1 (38 storeys); 319459 is the neighbouring Block 3 (37 storeys). Confirmed via streetdirectory + proptech.amicus.sg.
- **SEVIS ID (J-1):** `N0035644645`
- **J-1 Program Number:** `P-4-29642`
- **Petitioner:** Human Union Data Inc (HUD), 548 Market St PMB 18518, San Francisco, CA 94104
- **Attorney:** Plymouth Street — Olivia Zacks Esq (olivia@plymouthstreet.com), Katie (katie@plymouthstreet.org), Lisa Wehden (lisa@plymouthstreet.com)
- **Service Center:** Vermont (Premium Processing)
- **RFE response deadline:** 2026-05-22 (filed ~May 11 per attorney)
- **Fax for RFE response:** (802) 860-6900
- **Premium inquiries:** vsc-premium.processing@uscis.dhs.gov

## What to do on retry (2026-05-27)

1. Reopen the portal Minh was filling out
2. Use the values above; A-Number = N/A
3. If it errors again, screenshot the error and ping Plymouth (Katie / Lisa) — they've been responsive throughout
4. Once submitted, update this file with submission confirmation

## 1Password write blocked

Service account is read-only. Minh needs to paste these into a new 1Password item himself (or do it from his GUI). Suggested:

- **Vault:** Personal - Safe (or Carnie if intended for agent reads later)
- **Title:** `O-1 Visa Application (Plymouth Street)`
- **Category:** Secure Note or Login
- **Fields:** all the values above (receipt #, A#, SEVIS, etc.)

Cron reminder set for 2026-05-27 09:00 SGT — will post in #automations with a permalink back to the originating thread.

