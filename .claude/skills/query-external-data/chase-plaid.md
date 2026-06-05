# Chase Bank via Plaid

> **STATUS: BLOCKED** — Plaid removed free Development tier. Only Sandbox (fake banks) and Production (requires onboarding approval) available. Not worth the hassle for personal use when DBS is primary account. Revisit if spending significant time in SF.
>
> *Last checked: 2026-01-21*

**Source:** [plaid.com](https://plaid.com)  
**Docs:** https://plaid.com/docs/  
**Script:** `toolkit/plaid_chase.py`

---

## Setup

### 1. Create Plaid Account

1. Go to https://dashboard.plaid.com/signup
2. Free tier works for personal use (100 items)
3. Get API keys: Dashboard → Keys → Copy `client_id` and secret

### 2. Request Development Access

Sandbox uses fake data. For real Chase data:
1. Dashboard → API → Request Development access
2. Takes ~1 day approval
3. Once approved, use Development secret (not Sandbox)

### 3. Store Credentials

Save in `ehoy/secrets/plaid.json` (gitignored):
```json
{
  "client_id": "YOUR_CLIENT_ID",
  "secret": "YOUR_DEVELOPMENT_SECRET"
}
```

---

## Script: toolkit/plaid_chase.py

```python
#!/usr/bin/env python3
"""
Chase transaction fetcher via Plaid API.

Usage:
    python toolkit/plaid_chase.py link      # First-time: connect Chase account
    python toolkit/plaid_chase.py fetch     # Fetch recent transactions
    python toolkit/plaid_chase.py fetch 90  # Fetch last 90 days
"""

import json
import sys
import webbrowser
from datetime import datetime, timedelta
from pathlib import Path

import plaid
from plaid.api import plaid_api
from plaid.model import (
    CountryCode,
    LinkTokenCreateRequest,
    LinkTokenCreateRequestUser,
    ItemPublicTokenExchangeRequest,
    Products,
    TransactionsGetRequest,
)

# Paths
SECRETS_DIR = Path(__file__).parent.parent / "secrets"
PLAID_CREDS = SECRETS_DIR / "plaid.json"
ACCESS_TOKEN_FILE = SECRETS_DIR / "plaid_chase_access_token.txt"
OUTPUT_DIR = Path(__file__).parent.parent.parent / "ehoy-data" / "raw" / "banking" / "chase"


def get_client():
    """Initialize Plaid client with stored credentials."""
    if not PLAID_CREDS.exists():
        print(f"Error: Create {PLAID_CREDS} with client_id and secret")
        sys.exit(1)
    
    creds = json.loads(PLAID_CREDS.read_text())
    
    config = plaid.Configuration(
        host=plaid.Environment.Development,
        api_key={
            'clientId': creds['client_id'],
            'secret': creds['secret'],
        }
    )
    return plaid_api.PlaidApi(plaid.ApiClient(config))


def link_account():
    """Create link token and open browser for Chase OAuth."""
    client = get_client()
    
    response = client.link_token_create(LinkTokenCreateRequest(
        user=LinkTokenCreateRequestUser(client_user_id='minh-ehoy'),
        client_name='ehoy',
        products=[Products('transactions')],
        country_codes=[CountryCode('US')],
        language='en'
    ))
    
    link_url = f"https://cdn.plaid.com/link/v2/stable/link.html?token={response.link_token}"
    print(f"\nOpening browser for Chase OAuth...")
    print(f"URL: {link_url}\n")
    webbrowser.open(link_url)
    
    print("After completing OAuth, paste the public_token here:")
    public_token = input("> ").strip()
    
    # Exchange for access token
    exchange = client.item_public_token_exchange(
        ItemPublicTokenExchangeRequest(public_token=public_token)
    )
    
    # Save access token
    SECRETS_DIR.mkdir(exist_ok=True)
    ACCESS_TOKEN_FILE.write_text(exchange.access_token)
    print(f"\nAccess token saved to {ACCESS_TOKEN_FILE}")
    print("You can now run: python toolkit/plaid_chase.py fetch")


def fetch_transactions(days: int = 30):
    """Fetch transactions for the last N days."""
    if not ACCESS_TOKEN_FILE.exists():
        print("Error: No access token. Run 'python toolkit/plaid_chase.py link' first")
        sys.exit(1)
    
    client = get_client()
    access_token = ACCESS_TOKEN_FILE.read_text().strip()
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days)
    
    print(f"Fetching transactions from {start_date} to {end_date}...")
    
    response = client.transactions_get(TransactionsGetRequest(
        access_token=access_token,
        start_date=start_date,
        end_date=end_date,
    ))
    
    transactions = response.transactions
    
    # Handle pagination
    while len(transactions) < response.total_transactions:
        response = client.transactions_get(TransactionsGetRequest(
            access_token=access_token,
            start_date=start_date,
            end_date=end_date,
            options={'offset': len(transactions)}
        ))
        transactions.extend(response.transactions)
    
    print(f"Found {len(transactions)} transactions\n")
    
    # Save to JSON
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR / f"transactions_{start_date}_{end_date}.json"
    
    txn_data = [
        {
            'date': str(t.date),
            'amount': t.amount,
            'name': t.name,
            'merchant_name': t.merchant_name,
            'category': t.category,
            'pending': t.pending,
            'transaction_id': t.transaction_id,
        }
        for t in transactions
    ]
    
    output_file.write_text(json.dumps(txn_data, indent=2))
    print(f"Saved to {output_file}")
    
    # Print summary
    print("\n--- Recent Transactions ---")
    for t in transactions[:20]:
        print(f"{t.date} | ${t.amount:>8.2f} | {t.name[:40]}")
    
    if len(transactions) > 20:
        print(f"... and {len(transactions) - 20} more")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == 'link':
        link_account()
    elif cmd == 'fetch':
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        fetch_transactions(days)
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

---

## Usage

### First Time: Connect Chase

```powershell
pip install plaid-python
python toolkit/plaid_chase.py link
```

This opens browser → Chase OAuth → paste public_token back → saves access_token.

### Fetch Transactions

```powershell
python toolkit/plaid_chase.py fetch      # Last 30 days
python toolkit/plaid_chase.py fetch 90   # Last 90 days
```

Output saved to: `ehoy-data/raw/banking/chase/transactions_[start]_[end].json`

---

## Data Location

```
C:\Users\minh1\local\ehoy-data\raw\banking\chase\
└── transactions_2026-01-01_2026-01-20.json
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `ITEM_LOGIN_REQUIRED` | Chase session expired. Run `link` again. |
| `INVALID_CREDENTIALS` | Check `secrets/plaid.json` client_id/secret |
| `PRODUCT_NOT_READY` | Wait ~30 seconds after linking, then retry |
| `NO_ACCOUNTS` | Chase OAuth didn't complete. Try `link` again. |

---

## Security Notes

- Access token stored in `secrets/` (gitignored)
- Token is long-lived but Chase may require re-auth periodically
- Plaid sees transaction data but not login credentials
- Free tier: 100 items (1 item = 1 bank connection)
