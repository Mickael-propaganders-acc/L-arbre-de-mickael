# DBS Bank Data

*Last updated: 2026-01-20*

DBS (Singapore) does not have API access — Singapore has no open banking mandate. Manual export required.

---

## Data Location

```
C:\Users\minh1\local\ehoy-data\raw\dbs\
├── 2026-01-15-transaction-history-export\    # CSV exports (6mo rolling)
│   ├── *.csv                                  # Transaction history
│   └── (multiple accounts possible)
└── DBS_POSB Consolidated Statement_*.pdf      # Monthly PDF statements (2021-present)
```

---

## Export Process

### Transaction History (CSV)

1. Login to DBS digibank (web or app)
2. Navigate: **My Account** → **View Transaction History**
3. Select account and date range (max 6 months)
4. Click **Download** → CSV format
5. Save to `ehoy-data/raw/dbs/[date]-transaction-history-export/`

**Naming convention:** `[account-hash].[account-number].csv`

**Limitations:**
- 6 months max per export
- Need to export periodically to maintain history
- Multiple accounts = multiple files

### Monthly Statements (PDF)

1. Login to DBS digibank
2. Navigate: **eStatements & eAdvices**
3. Download consolidated statements
4. Save to `ehoy-data/raw/dbs/DBS_POSB Consolidated Statement_[Mon][Year].pdf`

**Note:** PDFs are password-protected but pdfplumber can read them without password.

---

## CSV Format

```csv
Account Details For:,My Account120-747738-6
Statement as at:,15 Jan 2026
Currency:, SGD - Singapore Dollar
Available Balance:,10233.58
Ledger Balance:,10302.25

Transaction Date,Value Date,Statement Code,Reference,Debit Amount,Credit Amount,Client Reference,Additional Reference, Misc Reference
15 Jan 2026,,ADV,ICT, , 8546.43,20260115ISPTSGSGBRT0119379,...
13 Jan 2026,,POS,BAT, 29.02, ,OPENAI *CHATGPT SUBSCR OP USA 10JAN,...
```

**Key columns:**
- `Transaction Date` — When transaction posted
- `Debit Amount` — Money out (subscriptions, purchases)
- `Credit Amount` — Money in (salary, transfers)
- `Client Reference` — Merchant name + location + date

---

## Common Queries

### Find Subscriptions (PowerShell)

```powershell
# Read CSV and filter for subscription-like merchants
$csv = Import-Csv "C:\Users\minh1\local\ehoy-data\raw\dbs\2026-01-15-transaction-history-export\*.csv"
$keywords = @('SUBSCRI', 'NETFLIX', 'SPOTIFY', 'GOOGLE', 'MICROSOFT', 'AMAZON', 'CLAUDE', 'OPENAI', 'ANTHROPIC')
$csv | Where-Object { 
    $ref = $_.'Client Reference'
    $keywords | ForEach-Object { $ref -match $_ } | Where-Object { $_ }
} | Select-Object 'Transaction Date', 'Debit Amount', 'Client Reference'
```

### Read PDF Statements (Python)

```python
import pdfplumber

with pdfplumber.open('DBS_POSB Consolidated Statement_Jan2025.pdf') as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        # Filter for subscription keywords
        for line in text.split('\n'):
            if any(kw in line.upper() for kw in ['NETFLIX', 'SPOTIFY', 'GOOGLE']):
                print(line)
```

---

## Subscription Audit Workflow

Performed monthly (~20th of each month). See task #239.

1. **Export fresh CSV** from digibank (covers last 6 months)
2. **Run subscription scan** — grep for recurring merchant patterns
3. **Cross-reference with PDFs** — for annual subs, check same month last year
4. **Identify patterns:**
   - Monthly: appears every month
   - Annual: appears once per year (check Jan for Jan-billed annuals)
   - Usage-based: variable amounts (Colab, API credits)
5. **Cancel unused** via browser automation or manual
6. **Update subscription doc** at `Obsidian Vault/Personal/admin/paid-subscriptions/README.md`
7. **Log to Daily Notes**

**Last audit:** 2026-01-20
- Cancelled: Netflix, Amazon Prime, DoAnythingMachine, LinkedIn Premium
- Savings: ~$840/yr

