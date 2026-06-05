# Twitter Toolkit

Scripts for processing Twitter data exports.

## Location

`ehoy/toolkit/internal/twitter/`

## Scripts

| Script | Purpose | Usage |
|--------|---------|-------|
| `analyze_twitter_dms.py` | List all DM contacts with stats | `python analyze_twitter_dms.py` or `--search KEYWORD` |
| `search_twitter_dms.py` | Search DMs for keyword | `python search_twitter_dms.py <keyword>` |
| `resolve_handles.py` | (TODO) Map handles/names → User IDs | See task #00000225 |

## Data Location

Export: `ehoy-data/raw/twitter/twitter-2025-12-31-.../data/`

Key files:
- `direct-messages.js` — 1:1 DMs
- `direct-messages-group.js` — Group DMs
- `following.js` — Accounts you follow
- `follower.js` — Accounts following you
- `tweets.js` — Your tweets (may contain @mentions)

## Constants

```python
MY_ID = "969181169408385025"  # @menhguin
```

## Known Handle → ID Mappings

| Handle | User ID | Source |
|--------|---------|--------|
| @menhguin | 969181169408385025 | account.js |
| @voidasuka | 2758050649 | DM context |
| @vikhyatk | 17406365 | DM context |

See `Notes/relationships/twitter-dm-contacts.md` for full analysis.
