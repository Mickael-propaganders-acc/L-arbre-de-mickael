# architecture/ — How things work (the technical layer)

*Last verified: 2026-05-23*

This folder is the **operational reference layer** of ehoy. Read it when you need to know how a system actually works, where its config lives, what its known bugs are, and how to debug it. Pair with `hive/<area>/` for *state* (current portfolios, watchlists, snapshots, personal facts) — the architecture/ vs hive/ split is documented in `TOOLS.md` § Navigation.

For the canonical platform reference table (which file to read when, what each one covers, dependency map), see `TOOLS.md` § Platform Reference.

---

## Conventions for new and edited docs

These conventions exist to keep the folder readable as ground truth across many agents. When in doubt, follow them; when you must deviate, surface why.

### File header

Every file in `architecture/` opens with:

```markdown
# <Title>

*Last verified: YYYY-MM-DD*

<One-line description, plain text, no italic. Or one paragraph if needed.>
```

- Dates are always **ISO YYYY-MM-DD**. Convert `Apr 5 2026` / `April 5, 2026` / `5 Apr 2026` to `2026-04-05`.
- If both `Last updated:` and `Last verified:` exist, keep `Last verified:` only.
- The description is one line or one paragraph — not two paragraphs.

### `[CUSTOM]` callouts

If a file documents anything non-default (custom script, patched plugin, non-default macOS setting, bespoke launchd plist, etc.), add this callout **right after the header block**:

```markdown
> **[CUSTOM]** This file documents custom <X>. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.
```

Why: makes custom solutions self-identifying so future agents can assess whether the workaround is still needed, and prevents confusion when a model assumes default behavior. `custom-scripts-and-crons.md` is the central registry of everything custom across the ecosystem.

### Bug / incident / workaround entries — Chesterton's Fence format

Document the *mechanism* that caused the problem, not just the workaround. Use this shape:

```markdown
### <Descriptive title> (YYYY-MM-DD)

**Status:** active | stale | resolved
**Symptom:** <user-visible behavior>
**Error:** `<exact error message, if applicable>`
**Affects:** <versions, hosts, configs>

**Mechanism:** <WHY it happens — the root cause. Explain the internal
behavior that produces the symptom. This is the Chesterton's Fence
context: the reason the workaround exists.>

**Workaround:** <What to do, and WHY it works given the mechanism above.>

**Obsolescence signal:** <How to verify if this bug is fixed. Specific
test steps. If the test passes, flag this entry for removal.>
```

Field-by-field rationale (each one earns its keep):
- *Status* — quick triage without reading the full entry. `active` = currently a problem; `stale` = uncertain; `resolved` = kept for historical record (don't delete; we don't know if it'll re-emerge).
- *Symptom / Error* — separate because Error is greppable (you'll search for the exact string when debugging) and Symptom is the user-visible behavior.
- *Affects* — versions / hosts / configs. Lets future agents skip entries that don't apply.
- *Mechanism* — the **WHY**. This is the field a future agent (or smarter model) reads to decide whether the workaround is still needed. If the mechanism no longer exists (e.g. upstream fixed the root cause), the workaround is obsolete.
- *Workaround* — what to do **plus** why it works. Not just a copy-paste recipe.
- *Obsolescence signal* — the entry's self-destruct test. If the test passes, the entry is obsolete and can be removed. This is what prevents indefinite accumulation of stale workarounds.

### What NOT to do — Chesterton's Fence applies

- **Do not** write imperative prohibitions ("always do X" / "never use Y") without explaining why. A future agent (or a smarter model) needs the mechanism to decide whether the rule still applies.
- **Do not** remove `[CUSTOM]` annotations or workaround entries even if they look old. If you can't determine why something was added, leave it. Removing it risks re-introducing the failure it was added to prevent.
- **Do not** silently strip 10-20% of a doc "for conciseness." Dense explanation is the point. If you're rephrasing, preserve every sentence's content. The cost of a redundant sentence is negligible; the cost of losing context is high.
- **Do not** change technical claims (paths, commands, version numbers, host names) without first verifying the new claim is correct.
- **Do not** reorganize section order aggressively if the existing flow makes sense. Standardize names + capitalization first; only reorganize when there's a clear win.

### Section hierarchy + standard order (loose)

`## Section` for top-level, `### Subsection` for subsections. Avoid `####` unless absolutely necessary.

When sections naturally fit this order, prefer it:

1. Overview / Quick Start
2. Architecture / How it works
3. Configuration / Setup
4. Operations / Usage
5. Troubleshooting / Known Issues
6. History / Notes / Migration log

Standardize section *names* and capitalization (`Quick start` → `Quick Start`, `troubleshooting` → `Troubleshooting`). Don't aggressively reorder if it would lose context.

### Code blocks

Triple-backtick with language hint where applicable:

````
```bash
openclaw gateway status
```

```json
{"key": "value"}
```

```yaml
gateway:
  bind: lan
```

```python
import sys
```
````

No language hint for plaintext (logs, free-form output).

### Tables

Simple GitHub-flavored markdown. Don't over-format. If a table works, leave it.

### Inline links

Full URLs in markdown links. Don't shorten or restructure.

### Trailing whitespace

Strip end-of-line whitespace. Max one trailing blank line at end-of-file.

---

## Cross-references

- `TOOLS.md` (`/Users/minh/.openclaw/workspace/TOOLS.md`) — top-level operational entry. Platform Reference table, navigation, dependency map, process design principles.
- `custom-scripts-and-crons.md` (this folder) — central registry of every custom script, cron, LaunchAgent, and non-default config.
- `hive/<area>/` — *state* (durable life-area knowledge). architecture/ is *how it works*; hive/ is *where things currently stand*.

---

## Updating these conventions

If a convention here becomes wrong (because tooling shifted, or because the convention itself is hurting more than helping), surface the friction in `tasks/todo.csv` or in chat. Don't silently break with the convention — and don't silently follow it when it's clearly wrong. Either path is fine; both need to leave a trail.

When this file (`architecture/README.md`) itself needs updating, update it in the same PR / commit as the convention change. The convention and its documentation should never drift apart.
