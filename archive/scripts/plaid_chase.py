# ARCHIVED 2026-03-13: Chase transaction fetcher via Plaid API. Never actually used — monthly finance cron handles DBS directly, and Chase is secondary (manual login).

#!/usr/bin/env python3
"""
Chase transaction fetcher via Plaid API.

Usage:
    python scripts/plaid_chase.py link      # First-time: connect Chase account
    python scripts/plaid_chase.py fetch     # Fetch recent transactions
    python scripts/plaid_chase.py fetch 90  # Fetch last 90 days

Setup:
    1. pip install plaid-python
    2. Create secrets/plaid.json with {"client_id": "...", "secret": "..."}
    3. Run: python scripts/plaid_chase.py link
"""

import json
import sys
import webbrowser
from datetime import datetime, timedelta
from pathlib import Path

try:
    import plaid
    from plaid.api import plaid_api
    from plaid.model.country_code import CountryCode
    from plaid.model.link_token_create_request import LinkTokenCreateRequest
    from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
    from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
    from plaid.model.products import Products
    from plaid.model.transactions_get_request import TransactionsGetRequest
    from plaid.model.transactions_get_request_options import TransactionsGetRequestOptions
except ImportError as e:
    print(f"Import error: {e}")
    print("\nTry: pip install plaid-python")
    sys.exit(1)

# Paths
SCRIPT_DIR = Path(__file__).parent
SECRETS_DIR = SCRIPT_DIR.parent / "secrets"
PLAID_CREDS = SECRETS_DIR / "plaid.json"
ACCESS_TOKEN_FILE = SECRETS_DIR / "plaid_chase_access_token.txt"
OUTPUT_DIR = SCRIPT_DIR.parent.parent / "ehoy-data" / "raw" / "banking" / "chase"


def get_client():
    """Initialize Plaid client with stored credentials."""
    if not PLAID_CREDS.exists():
        print(f"Error: Create {PLAID_CREDS} with client_id and secret")
        print("""
Example secrets/plaid.json:
{
    "client_id": "your_client_id_here",
    "secret": "your_development_secret_here"
}

Get these from: https://dashboard.plaid.com/developers/keys
""")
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
    
    print("Creating link token...")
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
    
    print("=" * 60)
    print("Complete the OAuth flow in your browser.")
    print("After connecting Chase, you'll see a public_token.")
    print("=" * 60)
    print("\nPaste the public_token here:")
    public_token = input("> ").strip()
    
    if not public_token:
        print("No token provided. Aborting.")
        sys.exit(1)
    
    # Exchange for access token
    print("\nExchanging public token for access token...")
    exchange = client.item_public_token_exchange(
        ItemPublicTokenExchangeRequest(public_token=public_token)
    )
    
    # Save access token
    SECRETS_DIR.mkdir(exist_ok=True)
    ACCESS_TOKEN_FILE.write_text(exchange.access_token)
    print(f"\n✓ Access token saved to {ACCESS_TOKEN_FILE}")
    print("\nYou can now run: python scripts/plaid_chase.py fetch")


def fetch_transactions(days: int = 30):
    """Fetch transactions for the last N days."""
    if not ACCESS_TOKEN_FILE.exists():
        print("Error: No access token found.")
        print("Run 'python scripts/plaid_chase.py link' first to connect your Chase account.")
        sys.exit(1)
    
    client = get_client()
    access_token = ACCESS_TOKEN_FILE.read_text().strip()
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days)
    
    print(f"Fetching transactions from {start_date} to {end_date}...")
    
    try:
        response = client.transactions_get(TransactionsGetRequest(
            access_token=access_token,
            start_date=start_date,
            end_date=end_date,
        ))
    except plaid.ApiException as e:
        error = json.loads(e.body)
        print(f"Error: {error.get('error_message', str(e))}")
        if error.get('error_code') == 'ITEM_LOGIN_REQUIRED':
            print("\nChase session expired. Run 'python scripts/plaid_chase.py link' to reconnect.")
        sys.exit(1)
    
    transactions = response.transactions
    
    # Handle pagination
    while len(transactions) < response.total_transactions:
        print(f"  Fetching more... ({len(transactions)}/{response.total_transactions})")
        response = client.transactions_get(TransactionsGetRequest(
            access_token=access_token,
            start_date=start_date,
            end_date=end_date,
            options=TransactionsGetRequestOptions(offset=len(transactions))
        ))
        transactions.extend(response.transactions)
    
    print(f"✓ Found {len(transactions)} transactions\n")
    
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
    print(f"Saved to {output_file}\n")
    
    # Print summary
    print("--- Recent Transactions ---")
    for t in transactions[:20]:
        pending = " (pending)" if t.pending else ""
        print(f"{t.date} | ${t.amount:>8.2f} | {t.name[:40]}{pending}")
    
    if len(transactions) > 20:
        print(f"... and {len(transactions) - 20} more")
    
    # Summary stats
    total_spent = sum(t.amount for t in transactions if t.amount > 0)
    total_received = sum(-t.amount for t in transactions if t.amount < 0)
    print(f"\n--- Summary ({days} days) ---")
    print(f"Total spent:    ${total_spent:,.2f}")
    print(f"Total received: ${total_received:,.2f}")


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
