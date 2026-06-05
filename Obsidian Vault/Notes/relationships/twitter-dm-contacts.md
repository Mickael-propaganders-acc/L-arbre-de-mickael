# Twitter DM Contacts Analysis

Generated: 2026-01-12
Source: Twitter data export (2025-12-31)
Total unique contacts: 3,248

## Identified Priority Contacts

| Handle | User ID | Messages | Last Contact | Notes |
|--------|---------|----------|--------------|-------|
| @voidasuka (Asuka) | 2758050649 | 512 (sent: 218, recv: 294) | 2025-11-26 | Partner. First contact 2025-01-31. |
| @vikhyatk (Vik) | 17406365 | 83 (sent: 44, recv: 39) | 2025-11-11 | Moondream paper. Follow up pending. |
| RAGEN collaborator? | 4761174372 | 10 (sent: 3, recv: 7) | 2025-09-30 | Mentioned RAGEN paper. Possibly Zihan? |

## Still Unidentified

- **@cqzou** — No direct handle mention found in DMs. Need Minh to confirm user ID.
- **@wzihanw** — No direct handle mention. User 4761174372 seems related to RAGEN but unconfirmed.

## Top 20 by Message Count

| # | User ID | Msgs | Sent | Recv | Last | Sample |
|---|---------|------|------|------|------|--------|
| 1 | 1806872409003495424 | 911 | 545 | 366 | 2025-11-20 | Hahaha awesome |
| 2 | 1507697433593098244 | 626 | 274 | 352 | 2025-08-31 | Cool! Will let my friends know! |
| 3 | **2758050649** (@voidasuka) | 512 | 218 | 294 | 2025-11-26 | reminds me of some things u say |
| 4 | 1266209887601569797 | 426 | 194 | 232 | 2025-10-30 | oke |
| 5 | 908023908166623234 | 373 | 190 | 183 | 2025-11-28 | Yo there is FOOD |
| 6 | 1455133915316903936 | 330 | 102 | 228 | 2025-07-26 | put the reward signals in the bag lil bro |
| 7 | 281798056 | 269 | 144 | 125 | 2025-05-22 | yeah that's suboptimal |
| 8 | 1433579471672680453 | 232 | 94 | 138 | 2025-03-21 | billion dollar bills on the sidewalk |
| 9 | 876014904016199680 | 228 | 106 | 122 | 2025-11-23 | congrats welcome to the US! |
| 10 | 1543863542017040384 | 203 | 109 | 94 | 2025-06-03 | his dms are open |
| 11 | 1917788882911059968 | 189 | 76 | 113 | 2025-10-20 | happy diwali! |
| 12 | 1725378831849304064 | 179 | 79 | 100 | 2025-09-15 | Only if I can steal them |
| 13 | 3382720905 | 160 | 75 | 85 | 2025-10-11 | will get back to u if this is a thing |
| 14 | 1796049156555030528 | 149 | 62 | 87 | 2025-11-12 | Yesss thank you! yayyy |
| 15 | 936992731 | 113 | 50 | 63 | 2025-06-05 | constantly doing random stuff |
| 16 | 776659673424404480 | 112 | 57 | 55 | 2025-11-11 | yes from Jay, book it |
| 17 | 1499415401763115019 | 107 | 55 | 52 | 2025-11-04 | chat w CEO for collabs |
| 18 | 1204841211909038080 | 105 | 33 | 72 | 2025-06-11 | busy w other work |
| 19 | 2942328475 | 102 | 44 | 58 | 2025-09-10 | imma check it out tomo |
| 20 | 1506939331738419205 | 98 | 17 | 81 | 2025-11-04 | cracked initial test |

## Search Tools

**Location:** `ehoy-data/toolkit/twitter/`

```powershell
# Search by keyword
python ehoy-data/toolkit/twitter/search_twitter_dms.py "moondream"

# Full analysis
python ehoy-data/toolkit/twitter/analyze_twitter_dms.py

# Search in samples
python ehoy-data/toolkit/twitter/analyze_twitter_dms.py --search "ragen"
```

**Note:** Old copies in `ehoy/toolkit/` should be deleted (hardcoded paths).

## Data Location

- Export: `ehoy-data/twitter/twitter-2025-12-31-.../data/`
- DMs: `direct-messages.js` (1:1), `direct-messages-group.js` (group chats)
- Your ID: 969181169408385025 (@menhguin)
