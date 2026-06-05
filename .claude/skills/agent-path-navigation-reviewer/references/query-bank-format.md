# Query Bank Format

Each query in `tasks/reviews/navigation-queries.md` follows this format:

```markdown
### [CATEGORY] Query title
- **Query:** "Natural language question as a user would ask it"
- **Expected answer in:** `path/to/file.md` § Section Name
- **Max hops:** N
- **Source:** [bank / diff-generated / real-minh-query]
- **Notes:** Any context about why this query matters or what it tests
```

## Categories

| Category | Tests |
|----------|-------|
| `infra` | SSH access, gateway management, restart procedures, config locations, Tailscale |
| `credentials` | 1Password, secrets management, API keys, token storage |
| `cron` | Cron job management, daily review, scheduled tasks, reminders |
| `skills` | Finding skills, invoking skills, skill trigger patterns |
| `tasks` | todo.csv, task-files, archival, project IDs |
| `people` | Contacts, relationships, Slack user IDs |
| `architecture` | File structure, where things live, repo organization |
| `logging` | Daily notes, diary, memory files, external sources |

## Difficulty Levels

- **Easy:** Answer is in claude.md itself or one hop away
- **Medium:** Requires 2-3 hops through cross-references
- **Hard:** Requires following a redirect, checking archived content, or using grep as documented fallback

## Adding Queries

When adding queries, include the source:
- `bank` — Manually written test case
- `diff-generated` — Auto-generated from a git diff
- `real-minh-query` — Extracted from actual Slack messages or `log/daily/` notes where Minh asked a navigation question

Real queries are the hardest and most valuable — they test what humans actually need, not what we think they need.
