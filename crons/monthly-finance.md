# Monthly Finance + Health + Crypto Review (#341, #649, #658)

> Combined monthly finance reminder + health/supplements review + autonomous crypto buy session.
>
> **Schedule:** `0 15 24 * *` (24th of month, 3:00 PM, ~midday-ish) — Asia/Singapore
> **Delivery:** #automations (C0ACD2BU01X)
>
> *Note (2026-05-11):* moved from 1st 6pm → 24th 3pm of month, and added Health section, to align with Minh's 21-day pillbox refill cadence. Originally `monthly-finance-oura.md`; Oura step removed Apr 2026 (OAuth→PAT migration). Renamed to `monthly-finance.md` 2026-05-05, expanded to include health 2026-05-11. If anything still references the old paths/schedule, fix it.
>
> **Design context threads (read these for rationale before iterating on this cron):**
> - Health audit + stack rebalance discussion: <https://menhguin.slack.com/archives/C0AQFB1GZ7D/p1778042758156649> (Slack #health, May 2026)
> - Cron consolidation + R1/R2 plan + finance audit kickoff: <https://menhguin.slack.com/archives/C0AQ6B95UJK/p1778490264731209> (Slack #finance, May 11 2026)

## Health + Supplements Review (#658, #659)

*This section is a reminder checklist for Minh — do not execute supplement decisions automatically; surface the open items and let Minh decide.*

1. **Pillbox refill** — current 21-day batch should be ending; refill the 3x-weekly pillbox (3 doses/day × 7 days = 21 compartments).
2. **Open items checklist** — walk through `hive/health/supplements.md` § *Next Audit Checklist* and confirm each box (tick, defer with reason, or escalate to a sub-thread).
3. **Tier B trial check-ins:**
   - Saffron Affron (4-6 wk binary decide — keep / drop / extend washout)
   - Boron (12 wk default-keep)
   - L-tyrosine (use-case log review, 2-3/wk situational)
   - KSM-66 Ashwagandha (eligible to start once Tier A+B stable?)
4. **Dose / source confirmations:**
   - Creatine at target 10-15g/day daily, sourced from iHerb bulk?
   - Protein source decided (post-taste-test — ISOPURE / Nitro-Tech / ON / MyProtein SG isolate)?
   - D3 serum level adequate (if blood test recently done)?
5. **Genomics integration** (if Nucleus results in) — MTHFR → methylfolate vs folic acid? APOE → saturated fat sensitivity? VDR → D3 dose adjustment?
6. **BOTEC refresh** — re-run the EV BOTEC table in `hive/health/supplements.md` using actual churn data from the past cycle.
7. **Pillbox skip-pattern audit** — any compartments routinely left full? That's a take-rate signal worth investigating.
8. **Travel prep (if upcoming trip):** travel pillbox + AppNut creatine tub for portable dosing? Customs check on supplements going through the destination's import rules?
9. **Concerta washout discussion** — if not raised yet with prescriber, surface as agenda item for next med refill appointment.

Flag any items requiring a deeper sub-thread (e.g., dropping a Tier B item, re-routing supplement sourcing) and file as sub-tasks under #658 / #659.


## Finance Reminders

*This section is a reminder checklist for Minh — do not execute any of these automatically.*

1. **Chase login** — log into chase.com to prevent account lockout (must be monthly)
2. **DBS export** — export last 6mo transaction CSV from digibank, save to `ehoy-data/raw/dbs/`
3. **Subscription scan** — cross-check DBS CSV for recurring charges, update `hive/finance/general/spending/subscriptions/audit-YYYY-MM.md` (create new dated audit file each pass; do not overwrite past audits)
4. **Quick review** — any new charges that look wrong?
5. **IBKR USD buffer check** — is IBKR cash balance above $3k? If not, nag to transfer from DBS USD wallet.
6. **Warp vs DBS FX rate compare** — HUD pays in USD; Warp can land funds either as USD or pre-convert. Pull (a) latest Warp USD→SGD conversion rate from Warp dashboard or last paystub, (b) DBS USD→SGD telegraphic/board rate from digibank, (c) the spot mid-market (xe.com or Wise comparison). Compute the spread each charges. Whichever is tighter = where USD→SGD should be converted. Suspected DBS spread is ~1%; Warp spread unknown but likely similar or worse. Log result to `hive/finance/accounts/fee-management.md` under a new "Warp vs DBS FX" decision-log entry. If they differ by >0.3% in either direction, update the IBKR deposit matrix accordingly. (Ref: task #676.)
7. **Investment plan for this month** — review `hive/finance/investments/watchlist.md` (formerly `hive/investing/monthly-buy-plan.md`, renamed 2026-05-10, relocated 2026-05-26 CFP refactor). What are the target buys this month? Update prices, check if any have moved significantly. Remind Minh of the plan and ask if anything changed.
8. **Reimbursement check** — any outstanding HUD reimbursements or backlogged pay?
9. **Big-ticket promo/discount scan** (added 2026-06-02) — for any anticipated big-ticket items (Apple hardware, travel bookings, conference flights, electronics, furniture, supplements bulk reorders):
   - Check current cashback/aggregator promos on **SingSaver**, **MoneySmart**, **The MileLion**, **Sethisfy** for whichever card/category applies.
   - Check official merchant promos (Apple Store SG education/AppleCare bundles, Booking.com Genius tier, United MileagePlus offers, Klook/Trip.com seasonal deals).
   - Check DBS/Chase/UOB seasonal credit-card spend-and-redeem campaigns (Q1 March Madness, Q3 back-to-school, Q4 year-end are typical windows).
   - Surface findings to Minh with: (a) item, (b) usual price, (c) best discount/promo found, (d) deadline, (e) net cashback/value if stacked with the optimal card.
   - Don't pull the trigger autonomously — Minh decides. Goal is just to ensure no large-ticket purchase happens at full price without a quick check.
   - Log any actioned promos to `hive/finance/general/spending/promos-log.md` (create on first use).

## Crypto Buys + Autonomous Command Testing (#649)

*Added 2026-05-05 — Minh is willing to experiment with autonomous crypto trading in a budget-bounded sandbox. Stock brokerage (>90% of net worth) remains agent-inaccessible. Initial seed: ~4k USDT received from Asuka via Nexo on 2026-05-05.*

*Execute this section semi-autonomously: propose, confirm with Minh, execute. Default to confirmation flow on every trade unless Minh has explicitly opted out for that session.*

1. **Inventory check** — query available crypto balances:
   - Run `crypto-com-app` skill: `npx tsx $SKILL_DIR/scripts/account.ts balances all` (fiat + crypto on Crypto.com)
   - Note other custody locations Minh holds USDT/crypto on (Nexo, on-chain wallets, etc.) — these are not directly tradeable via the skill but should be tracked. Ask Minh to confirm balances if uncertain.
   - Check weekly trading limit: `npx tsx $SKILL_DIR/scripts/account.ts trading-limit`
2. **Buy plan review** — open `hive/finance/investments/watchlist.md` and pull crypto entries (currently SOL, WLD; add others Minh flags). Refresh prices via `crypto-com-app coins.ts search` or coin discovery. Note big moves vs. last month.
3. **Propose buys** — message Minh in #automations with: (a) available crypto-tradeable USDT/USD, (b) recommended allocation across his crypto thesis names, (c) explicit dollar amounts and target tokens, (d) any rebalancing/swap suggestions. Format as a confirmable list ("Reply YES to execute as proposed, or adjust").
4. **Execute & log** — on confirmation, run the quote → confirm flow per the `crypto-com-app` skill SKILL.md. For each fill, append to the History section of `hive/finance/investments/watchlist.md` with date, ticker, amount, fill price, USD value.
5. **Self-eval** — at end of session, post a 3-bullet retro to #automations: (a) what worked, (b) friction points or missing capability, (c) any skill or workflow updates filed. If new tasks come out of this, file them in `tasks/todo.csv` with `category=finance`.

**Constraints:**
- Hard cap per month: stay within whatever USDT/USD is sitting in the Crypto.com fiat/crypto wallet — do not initiate cash deposits or bank transfers without explicit approval.
- Always require Minh's explicit YES per quotation in the first few months until the loop is calibrated.
- Never use the kill switch / API key revoke unless Minh explicitly asks.

References: `crypto-com-app` skill, `hive/finance/investments/watchlist.md`, `hive/finance/investments/thesis.md`, `hive/finance/investments/research/`

## X Bookmarks + Folders Export (#TBD)

*Added 2026-05-11 — X API v2 now has bookmark **folders** endpoints (`/folders` and `/folders/{folder_id}`), and bookmarks are on the Owned Reads tier at **$0.001/post**, so a full dump is cheap (~$1-2/month even for thousands of bookmarks). Older docs claimed an 800-bookmark cap; the live docs no longer mention any cap — first run is **also a probe** to confirm whether the cap is gone or still silently enforced.*

*Execute this section fully autonomously — no Minh confirmation needed. Just run, save, log, push. Surface a one-line cost + count summary to #automations at the end.*

**Credentials:** `op://Personal - Safe/X Developer API Key/credential` (OAuth 2.0 user access token, scope `bookmark.read tweet.read users.read`). If the token is expired, refresh using the `refresh_token` field on the same item against `https://api.x.com/2/oauth2/token` (client_id is on the same item). Document any auth issue you hit in `architecture/` so future runs don't re-debug.

**Steps:**

1. **Resolve user ID:**
   ```bash
   curl -s "https://api.x.com/2/users/me" -H "Authorization: Bearer $X_ACCESS_TOKEN" | jq -r .data.id
   ```
   Cache as `$X_USER_ID`. (Skip if already cached in `~/local/ehoy/architecture/x-api.md` — create that doc on first run.)

2. **List folders:**
   ```bash
   curl -s "https://api.x.com/2/users/$X_USER_ID/bookmarks/folders?max_results=100" \
     -H "Authorization: Bearer $X_ACCESS_TOKEN"
   ```
   Paginate via `next_token`. Save the full folder list to `~/local/ehoy-data/raw/x/bookmarks/YYYY-MM-DD/folders.json`.

3. **Export per-folder posts** (loop through folder IDs from step 2):
   ```bash
   curl -s "https://api.x.com/2/users/$X_USER_ID/bookmarks/folders/$FOLDER_ID?max_results=100&tweet.fields=created_at,author_id,public_metrics,entities,referenced_tweets,attachments,conversation_id&expansions=author_id&user.fields=username,name" \
     -H "Authorization: Bearer $X_ACCESS_TOKEN"
   ```
   Save each folder's full paginated dump to `~/local/ehoy-data/raw/x/bookmarks/YYYY-MM-DD/folder-{folder_id}.jsonl` (one tweet per line). Track running count of unique tweet IDs.

4. **Export all bookmarks (root, includes folder-organized ones too):**
   ```bash
   curl -s "https://api.x.com/2/users/$X_USER_ID/bookmarks?max_results=100&tweet.fields=created_at,author_id,public_metrics,entities,referenced_tweets,attachments,conversation_id&expansions=author_id&user.fields=username,name" \
     -H "Authorization: Bearer $X_ACCESS_TOKEN"
   ```
   Paginate via `next_token` until it disappears. Save to `~/local/ehoy-data/raw/x/bookmarks/YYYY-MM-DD/all.jsonl`. **Record the total count returned** — this is the cap-probe.

5. **800-cap probe:** if total returned is exactly 800 (or 799-801), the legacy cap is likely still enforced. If higher (or matches your believed total bookmark count), the cap is gone. Log finding to `architecture/x-api.md` § *Bookmarks endpoint cap status* with date + count.

6. **Archive to ehoy-data:**
   ```bash
   cd ~/local/ehoy-data
   git add raw/x/bookmarks/
   git commit -m "archive: X bookmarks + folders export $(date +%Y-%m-%d)"
   git push
   ```

7. **Report to #automations** (C0ACD2BU01X) — one message, format:
   ```
   📌 X bookmarks export complete (YYYY-MM-DD)
   - Folders: N
   - Total bookmarks: M (cap-probe: [likely capped at 800 / uncapped / unclear])
   - Cost: ~$X.XX (M × $0.001 + author expansions)
   - Archived: ehoy-data/raw/x/bookmarks/YYYY-MM-DD/
   ```

**Cost ceiling:** at $0.001/bookmark + $0.010 per unique author, even 5,000 bookmarks across 1,000 authors = $5 + $10 = $15. Surface a warning to #automations if estimated cost exceeds $25 in a single run.

**Why monthly:** the bookmarks endpoint has no `since_id` parameter, so incremental sync isn't supported — every run is a full export. Monthly cadence is the sweet spot between freshness and cost. If Minh ever wants this more often, file a task to move it to a dedicated weekly/biweekly cron.

---

## Slack Workspace Export Archival

*This section is automated — execute fully without asking.*

Slack workspace exports are scheduled monthly. The export completion email arrives at minh1228@gmail.com from Slack. This step handles detecting, notifying, and archiving the export.

**Steps:**

1. **Search Gmail** for recent Slack export emails:
   ```
   gog gmail search 'from:no-reply@slack.com subject:"Export complete" newer_than:35d' --max 3 --json --account minh1228@gmail.com
   ```

2. **If export email found:**
   - Extract the export page URL from the email body (typically `https://menhguin.slack.com/.../services/export`)
   - Post to #carnie-the-carnifex (C0ABMV03NJF): "🗂️ Slack workspace export is ready. Download from: [link]. Save to `~/local/ehoy-data/raw/slack/` and I'll auto-archive it."
   - Note: The download requires Slack web auth — agent cannot download directly.

3. **Check for new files** in `~/local/ehoy-data/raw/slack/`:
   - List all .zip files in the directory
   - Compare against the last known set (check git status)
   - If new/untracked .zip files exist:
     ```bash
     cd ~/local/ehoy-data
     git add raw/slack/
     git commit -m "archive: Slack workspace export $(date +%Y-%m-%d)"
     git push
     ```
   - Report what was archived.

4. **If no export email found and no new files:** Note "No new Slack export this month" and move on.

**Context:** Slack is the primary chatlog bus for all agent coordination — raw history is irreplaceable ground truth. Task #632 tracks verification of this automated flow.

---

References: `hive/finance/`, `hive/finance/investments/watchlist.md`, `hive/finance/general/spending/subscriptions/`
