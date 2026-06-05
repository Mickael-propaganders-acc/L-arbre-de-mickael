"""
Search Twitter DM export for keywords.
Usage: python search_twitter_dms.py <keyword>

Location: ehoy/scripts/internal/twitter/
Data: ehoy-data/raw/twitter/
"""
import json
import sys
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

def search(keyword: str):
    keyword = keyword.lower()
    dms = load_dms()
    results = []
    
    for conv in dms:
        conv_id = conv.get('dmConversation', {}).get('conversationId', 'unknown')
        messages = conv.get('dmConversation', {}).get('messages', [])
        
        for msg in messages:
            msg_data = msg.get('messageCreate', {})
            text = msg_data.get('text', '').lower()
            
            if keyword in text:
                results.append({
                    'conv_id': conv_id,
                    'sender': msg_data.get('senderId'),
                    'recipient': msg_data.get('recipientId'),
                    'date': msg_data.get('createdAt'),
                    'text': msg_data.get('text', '')[:200]
                })
    
    return results

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python search_twitter_dms.py <keyword>")
        sys.exit(1)
    
    keyword = sys.argv[1]
    print(f"Searching for '{keyword}' in Twitter DMs...\n")
    
    results = search(keyword)
    print(f"Found {len(results)} matches:\n")
    
    for r in results:
        print(f"[{r['date']}] Conv: {r['conv_id']}")
        print(f"  {r['sender']} -> {r['recipient']}")
        print(f"  {r['text'][:100]}...")
        print()
