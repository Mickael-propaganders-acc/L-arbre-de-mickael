# Monthly Finance Reminders (#341)

> Monthly finance reminder checklist.
>
> **Schedule:** `0 18 1 * *` (1st of month, 6:00 PM) — America/Los_Angeles
> **Delivery:** #automations (C0ACD2BU01X)

## Finance Reminders

*This section is a reminder checklist for Minh — do not execute any of these automatically.*

1. **Chase login** — log into chase.com to prevent account lockout (must be monthly)
2. **DBS export** — export last 6mo transaction CSV from digibank, save to `ehoy-data/raw/dbs/`
3. **Subscription scan** — cross-check DBS CSV for recurring charges, update `hive/finance/subscriptions/README.md`
4. **Quick review** — any new charges that look wrong?
5. **IBKR USD buffer check** — is IBKR cash balance above $3k? If not, nag to transfer from DBS USD wallet.
6. **Investment plan for this month** — review `hive/investing/monthly-buy-plan.md`. What are the target buys this month? Update prices, check if any have moved significantly. Remind Minh of the plan and ask if anything changed.
7. **Reimbursement check** — any outstanding HUD reimbursements or backlogged pay?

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

References: `hive/finance/`, `hive/investing/monthly-buy-plan.md`, `hive/finance/subscriptions/`
