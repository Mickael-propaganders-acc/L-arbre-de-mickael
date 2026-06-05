"""
Analyze Twitter DM export - list all conversation partners with stats.
Usage: python analyze_twitter_dms.py [--search KEYWORD]

Location: ehoy/toolkit/internal/twitter/
Data: ehoy-data/raw/twitter/
"""
import json
import sys
import os
from datetime import datetime
from collections import defaultdict
from pathlib import Path

# ehoy root and ehoy-data root
EHOY_ROOT = Path(__file__).parent.parent.parent.parent
EHOY_DATA_ROOT = EHOY_ROOT.parent / "ehoy-data"

# Auto-detect export directory in ehoy-data/raw/twitter/
TWITTER_DATA_ROOT = EHOY_DATA_ROOT / "raw" / "twitter"
EXPORT_DIR = None
for d in TWITTER_DATA_ROOT.iterdir():
    if d.is_dir() and d.name.startswith("twitter-"):
        EXPORT_DIR = d
        break

if not EXPORT_DIR:
    raise FileNotFoundError("No Twitter export directory found in ehoy-data/raw/twitter/")

DM_FILE = EXPORT_DIR / "data" / "direct-messages.js"
MY_ID = "969181169408385025"  # @menhguin

def load_dms():
    with open(DM_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    json_start = content.index('[')
    return json.loads(content[json_start:])

def parse_date(date_str):
    """Parse Twitter date format"""
    try:
        return datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S.%fZ")
    except:
        return datetime.min

def analyze():
    dms = load_dms()
    
    contacts = defaultdict(lambda: {
        'msg_count': 0,
        'sent_by_me': 0,
        'sent_by_them': 0,
        'first_msg': None,
        'last_msg': None,
        'last_msg_date': datetime.min,
        'first_msg_date': datetime.max,
        'sample_texts': []
    })
    
    for conv in dms:
        conv_id = conv.get('dmConversation', {}).get('conversationId', '')
        messages = conv.get('dmConversation', {}).get('messages', [])
        
        parts = conv_id.split('-')
        if len(parts) != 2:
            continue
        partner_id = parts[0] if parts[1] == MY_ID else parts[1]
        
        for msg in messages:
            msg_data = msg.get('messageCreate', {})
            if not msg_data:
                continue
                
            text = msg_data.get('text', '')
            sender = msg_data.get('senderId', '')
            date_str = msg_data.get('createdAt', '')
            date = parse_date(date_str)
            
            contacts[partner_id]['msg_count'] += 1
            
            if sender == MY_ID:
                contacts[partner_id]['sent_by_me'] += 1
            else:
                contacts[partner_id]['sent_by_them'] += 1
            
            if date > contacts[partner_id]['last_msg_date']:
                contacts[partner_id]['last_msg_date'] = date
                contacts[partner_id]['last_msg'] = text[:100]
            
            if date < contacts[partner_id]['first_msg_date']:
                contacts[partner_id]['first_msg_date'] = date
                contacts[partner_id]['first_msg'] = text[:100]
            
            if len(contacts[partner_id]['sample_texts']) < 5:
                contacts[partner_id]['sample_texts'].append(text[:150])
    
    return contacts

def search_in_contacts(contacts, keyword):
    """Search for keyword in message samples to help identify users"""
    keyword = keyword.lower()
    matches = []
    for user_id, stats in contacts.items():
        for sample in stats['sample_texts']:
            if keyword in sample.lower():
                matches.append((user_id, stats, sample))
                break
    return matches

def main():
    print(f"Analyzing Twitter DMs from {EXPORT_DIR.name}...\n")
    contacts = analyze()
    
    if len(sys.argv) > 2 and sys.argv[1] == '--search':
        keyword = sys.argv[2]
        print(f"Searching for '{keyword}'...\n")
        matches = search_in_contacts(contacts, keyword)
        for user_id, stats, sample in matches:
            print(f"User ID: {user_id}")
            print(f"  Messages: {stats['msg_count']} (me: {stats['sent_by_me']}, them: {stats['sent_by_them']})")
            print(f"  Match: {sample[:100]}...")
            print()
        return
    
    sorted_by_count = sorted(contacts.items(), key=lambda x: x[1]['msg_count'], reverse=True)
    sorted_by_recency = sorted(contacts.items(), key=lambda x: x[1]['last_msg_date'], reverse=True)
    
    print("=" * 80)
    print("TOP 30 BY MESSAGE COUNT")
    print("=" * 80)
    for i, (user_id, stats) in enumerate(sorted_by_count[:30], 1):
        last = stats['last_msg_date'].strftime('%Y-%m-%d') if stats['last_msg_date'] != datetime.min else 'N/A'
        print(f"{i:2}. ID: {user_id}")
        print(f"    Messages: {stats['msg_count']:4} (me: {stats['sent_by_me']:3}, them: {stats['sent_by_them']:3}) | Last: {last}")
        print(f"    Sample: {stats['sample_texts'][0][:80] if stats['sample_texts'] else 'N/A'}...")
        print()
    
    print("\n" + "=" * 80)
    print("TOP 20 BY RECENCY")
    print("=" * 80)
    for i, (user_id, stats) in enumerate(sorted_by_recency[:20], 1):
        last = stats['last_msg_date'].strftime('%Y-%m-%d %H:%M') if stats['last_msg_date'] != datetime.min else 'N/A'
        print(f"{i:2}. ID: {user_id} | Last: {last}")
        print(f"    Messages: {stats['msg_count']} | Last msg: {stats['last_msg'][:60] if stats['last_msg'] else 'N/A'}...")
        print()
    
    print(f"\nTotal unique DM contacts: {len(contacts)}")

if __name__ == '__main__':
    main()
