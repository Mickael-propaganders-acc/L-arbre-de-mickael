# Task #00000256: Auto-Create Skills Command/Workflow

## Prompt

Create a skill-creator workflow that automatically generates new skills following official Anthropic spec. Core kaizen philosophy — system improves itself.

**Key insight from research:** The official Agent Skills spec is now an open standard (agentskills.io) adopted by Cursor, Copilot, Codex, GitHub, etc. Skills should follow this spec for portability.

## Progress

### 2026-01-19 ~15:30 (Desktop session)

**Research completed:**
- Discovered fragmentation: anthropics/skills repo is outdated vs agentskills.io spec
- Official docs at platform.claude.com are canonical and current
- Spec is tiny and stable — skills work identically across Desktop, CC, API (only storage differs)

**Decision: Live docs over cached copies**
- Instead of maintaining local spec copy that rots, skill-creator just points to live URLs
- Claude fetches https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview and /best-practices when creating skills
- Thin customization layer for ehoy-specific preferences (storage location, naming)

**Created:**
- `.claude/skills/skill-creator/SKILL.md` — minimal ~50 line skill
- Added to CLAUDE.md skills table
- Added tasks #257 (provenance documentation) and #258 (source backups)

**Format convention discovered:**
- **System prompts** (CPP, CLAUDE.md) → XML tags (Claude trained on these for system prompt boundaries)
- **Skills** → Markdown headers (portable, follows official spec, human-readable docs)

This is principled: skills are "docs agents read from disk" not "instructions injected into system prompt." Different mechanism → different convention.

**Skill audit completed:**

| Skill | Name | Description | Body Format |
|-------|------|-------------|-------------|
| session-notes | ✅ | ⚠️ Fix "ALWAYS invoke" → third person | ⚠️ XML → headers |
| agent-task-workflow | ✅ | ⚠️ Fix "ALWAYS invoke" → third person | ⚠️ XML → headers |
| claudesday | ✅ | ✅ | ✅ Mixed/headers |
| daily-review | ✅ | ✅ | ✅ Headers |
| fill-in-forms | ✅ | ✅ | ✅ Headers |
| project-history | ✅ | ✅ | ✅ Headers |
| summon | ✅ | ✅ | ⚠️ XML → headers |
| agent-liveweb | ✅ | ✅ | ✅ Headers |
| skill-creator | ✅ | ✅ | ✅ Headers |

## Remaining Work

1. **Migrate XML → headers in skills** (session-notes, agent-task-workflow, summon)
   - Convert `<section_name>` tags to `## Section Name` headers
   - Preserve all content, just formatting change
   - Keep XML in any nested structures if they add clarity (e.g., code blocks, examples)

2. **Fix description wording:**
   - session-notes: "ALWAYS invoke when..." → "Session logging and note-taking protocol. Invoked when..."
   - agent-task-workflow: "ALWAYS invoke when..." → "Agent task lifecycle management. Invoked when..."

3. **Add format convention note to CLAUDE.md** ✅ DONE
   Added to `<process_design>` section.

4. **Audit all skill folders for orphaned subfiles**
   For each skill with split files, ensure SKILL.md has **inline references at point of use**, not just a directory listing at the bottom.
   
   Pattern to follow:
   ```markdown
   ## Some Section
   
   [Main content...]
   
   **For detailed X, see [subfile.md](subfile.md)**
   ```
   
   This ensures Claude reads subfiles WHEN relevant, not just when it scrolls to bottom.
   
   Skills with split files to audit:
   - session-notes/ (chat-link-format.md, compaction-and-transcripts.md, task-management.md)
   - agent-task-workflow/ (check for any splits)
   - summon/ (check for any splits)
   - Any others
   
   Optional: Add quick reference table at top of complex skills:
   ```markdown
   ## Quick Reference
   
   | If you need to... | Read |
   |-------------------|------|
   | Format chat links | chat-link-format.md |
   | Handle compaction | compaction-and-transcripts.md |
   ```

5. **Test skill activation** — Verify skills still trigger correctly after changes

## Verification

- [ ] All skills use markdown headers (no XML section tags)
- [ ] All descriptions are third-person ("Invoked when..." not "ALWAYS invoke when...")
- [x] skill-creator fetches live docs successfully (created)
- [x] Format convention documented in CLAUDE.md (added to `<process_design>`)
- [ ] All split files have inline references at point of use in parent SKILL.md
- [ ] Skills trigger correctly (manual test)

## Notes

- This is migration work, not feature work — bias toward minimal changes to reduce information loss
- XML content *within* sections (like code examples) is fine, just not for top-level structure
- The three skills needing migration are the largest/most complex — take care not to lose content
