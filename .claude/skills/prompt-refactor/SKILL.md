---
name: prompt-refactor
description: "Restructure and declutter prompts, skills, and instruction files — especially heavily human-written ones that have accumulated patches over time. Use when: 'clean up this prompt', 'restructure this skill', 'declutter this doc', 'refactor this SKILL.md', 'reorganise these instructions', 'dedup this file', 'this prompt is messy', 'tidy up the daily review prompt', or any request to improve the structure/readability of an instruction file without changing its meaning. NOT for writing new content or rewriting prose — this is specifically for structural cleanup of existing instructions."
---

# Prompt Refactor

Guidelines for restructuring and decluttering instruction files (prompts, SKILL.md, CLAUDE.md, etc.) that have accumulated patches over time. The core challenge: improve readability and flow for better instruction-following *without losing the subtle meaning embedded in the original prose*.

## Why This Exists

Instruction files accrete patches. Every time an agent misbehaves, the fix gets bolted on — usually at the top of the file ("put it here so it definitely gets read"). Over months, this produces files where:
- The same concept appears 2-3 times in slightly different words
- Sections that logically belong together are scattered across the file
- "CRITICAL" warnings are sprinkled throughout instead of living near the instructions they modify
- Version history, archaeological notes, and debugging changelogs clutter the signal
- The reading order doesn't match the execution order

The result: agents wade through noise, miss instructions because they're in unexpected places, and the file is hard to diff/audit. A structural cleanup — without changing the prose — can meaningfully improve instruction-following just by making the document read in the order the agent will execute it.

## The Core Constraint: Preserve Meaning

**Minor rephrasings silently strip explanatory weight.** This is the single most important principle. When a human wrote a paragraph with specific rationale bullets, collapsing them into a comma-separated list preserves the *labels* but drops the *reasoning*. Future agents reading the compressed version get a checklist; the original gives them the understanding to apply it correctly in novel situations.

Example of what NOT to do:

Original (good — each bullet has a reason):
```
1. **Create a plan with TodoWrite.** Break down the task into explicit steps.
   - Foundations first — what enables later steps?
   - Reversible before irreversible — safer to undo if wrong
   - Validate assumptions early — audit before committing
```

Bad rewrite (labels preserved, reasoning stripped):
```
1. **Create a plan (TodoWrite).** Break the task into steps — foundations first,
   reversible before irreversible, validate assumptions early.
```

The original has three separate points each with a *why*. The rewrite has one flat list. An agent reading the rewrite knows the order; an agent reading the original knows *why that order matters* and can adapt when the situation doesn't match the template.

**The rule: if you can't preserve both the label AND the reasoning in a merge, don't merge it.** When in doubt, leave the prose untouched and just move the section to a better location.

## Escalation Tiers

Work from most-reversible to least-reversible, exactly like `agent-task-workflow` recommends for code changes. Propose changes grouped by tier so the human can approve/reject by category.

### Tier 1: Pure Dedup (remove identical content)

Remove content that appears *verbatim* (or near-verbatim) in multiple places within the same file. The duplicate adds zero information — the agent reads the same thing twice.

- Only delete when you can point to the exact other location that has the same content
- When two copies differ slightly, keep the more detailed one
- Replace the deleted copy with a pointer if needed ("see X above")

### Tier 2: Merge Sections (combine related content)

Merge sections that cover the same topic but are scattered across the file. This is the most common cleanup — sections that were bolted on at different times and ended up in different places.

- Move the content, don't rewrite it
- If two sections say overlapping things in different words, combine them by keeping all unique content from both — interleave rather than summarize
- Preserve all original bullets, rationale paragraphs, and examples

### Tier 3: Reorder for Flow (move sections, no content change)

Rearrange sections so the document reads in execution order or logical dependency order. The principle: an agent reading top-to-bottom should encounter each instruction when it needs it, not before or after.

Common patterns:
- **Lifecycle ordering**: if the file describes a process (create → manage → complete), arrange sections in that order
- **Embed context near usage**: reference specs belong next to the phase that uses them, not in a preamble 200 lines away
- **Preamble minimization**: top-of-file should have only what the agent needs before starting. Everything else goes into the relevant section.

### Tier 4: Remove Dead Content

Delete content that no longer serves any agent:
- Version history changelogs (the file is in git — that's what git is for)
- Archaeological notes ("Replaces the former X skill, deprecated 2026-01-15")
- Quick Reference tables that just re-list the numbered steps above them
- Stale warnings about bugs that have been fixed

## Process

### 1. Read the Full File

Map the structure: every section header, what it covers, where it logically belongs. Identify:
- Duplicates (same content in two places)
- Orphaned sections (dangling at the bottom, referenced nowhere)
- Preamble bloat (patches accumulated at the top)
- Execution-order mismatches (instructions appearing before/after they're needed)

### 2. Propose Changes by Tier

Present a numbered list grouped by tier. Each change gets a one-line description of what moves where. The human machine-guns approve/reject.

### 3. Execute Approved Changes

Do the approved moves. After each commit, the diff should be auditable:
- Moves show as content appearing in a new location and disappearing from the old one
- Merges show interleaved content under unified headings
- Deletions are clearly dead content

### 4. Verify Nothing Was Lost

After changes, spot-check key phrases from the original to confirm they're still present. A quick grep comparison works:
```bash
for phrase in "KEY_PHRASE_1" "KEY_PHRASE_2"; do
  old=$(grep -c "$phrase" file.bak)
  new=$(grep -c "$phrase" file)
  [ "$old" = "$new" ] && echo "✅ $phrase" || echo "⚠️ $phrase: $old → $new"
done
```

## Anti-Patterns

- **Summarizing instead of moving.** If a section is too long, the fix is better structure (sub-headers, reordering), not compression. Compression loses meaning.
- **"Cleaning up" prose style.** This skill is about *structure*, not *voice*. The human wrote those words deliberately. If the phrasing is awkward, that's a separate conversation.
- **Merging things that look similar but serve different audiences.** A section telling the *creating* agent to fill in a field and a section telling the *executing* agent to read that field are complementary, not duplicative.
- **Removing "redundant" warnings.** If a warning appears because agents repeatedly got it wrong, it's earning its keep. Context on *why* it was added matters — check git blame or ask before removing repeated warnings.

## When NOT to Use This Skill

- Writing new content → just write it
- Rewriting prose for better style → discuss with the human first, this skill explicitly avoids it
- Major architectural changes (splitting files, creating new skills) → that's a design decision, not a refactor
- Files that are already clean → don't fix what isn't broken
