# DBS Bank

*Primary Singapore banking — My Account 120-747738-6*

## Wire / Deposit Details (USD)

For incoming USD wires / deposit switches (e.g. payroll, Chase outbound):

- **Bank Name:** DBS Bank
- **SWIFT Code:** `DBSSSGSG`
- **Account Number:** `1207477386` (same as 120-747738-6, no dashes)
- **Currency:** USD
- **Verified on:** Mar 6, 2026 (per HUD payroll/deposit portal screenshot, 2026-05-22)

## Access

- **Programmatic:** None. Singapore has no open banking mandate. No consumer API.
- **Manual:** digibank web or app (2FA required)
- **Agent (Carnie):** Can parse exported CSVs; browser relay possible for export automation (needs logged-in session)

## Data Location

```
ehoy-data/raw/dbs/
├── dbs-transaction-history-export/     # CSV exports (6mo rolling)
│   └── transaction_history_*.csv
└── DBS_POSB Consolidated Statement_*.pdf  # Monthly PDF statements (2021-present)
```

## Export Process

### Transaction History (CSV)

1. Login to DBS digibank (web or app)
2. Navigate: **My Account** → **View Transaction History**
3. Select account and date range (max 6 months)
4. Click **Download** → CSV format
5. Save to `ehoy-data/raw/dbs/dbs-transaction-history-export/`

**Limitations:**
- 6 months max per export
- Need to export periodically to maintain history
- Multiple accounts = multiple files

### Monthly Statements (PDF)

1. Login to DBS digibank → **eStatements & eAdvices**
2. Download consolidated statements
3. Save to `ehoy-data/raw/dbs/DBS_POSB Consolidated Statement_[Mon][Year].pdf`

PDFs are password-protected but `pdfplumber` can read them without password.

## CSV Format

```csv
"Transaction Date","Value Date","Statement Code","Description","Supplementary Code","Supplementary Code Description","Client Reference","Additional Reference","Status","Currency","Debit Amount","Credit Amount"
```

**Statement codes:** `POS` (point-of-sale), `ADV` (advice/transfers), `GR` (GIRO), `ATINT` (interest)

## Common Queries

```bash
# Find subscriptions
grep -iE 'SUBSCRI|NETFLIX|SPOTIFY|GOOGLE|MICROSOFT|OPENAI|CLAUDE|ANTHROPIC' \
  ~/local/ehoy-data/raw/dbs/dbs-transaction-history-export/*.csv

# Read PDF statements
python3 -c "
import pdfplumber
with pdfplumber.open('DBS_POSB Consolidated Statement_Jan2025.pdf') as pdf:
    for page in pdf.pages:
        print(page.extract_text())
"
```

## Audit Cadence

Monthly subscription audit (~1st of each month). Export CSV, scan for recurring merchants, update `subscriptions/` docs.

**Last export:** 2026-03-02 (Sep 2025 – Feb 2026)
**Last audit:** 2026-03-02

---

*Consolidated from `.claude/skills/query-external-data/dbs.md` + `banks-and-cards/README.md` — 2026-03-02*
