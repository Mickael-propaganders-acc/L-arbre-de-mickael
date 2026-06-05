# Task #268: Git-Based Agent Coordination System

## Source

Chat: https://claude.ai/chat/e8ad9f53-e2a7-4fef-941a-0c6a86078ef3
Date: 2026-01-21

## Core Hypothesis

Models reach for git naturally (RL prior from training data). They don't reach for custom gc systems even when available. Instead of fighting the gradient, use git primitives as the coordination layer.

**The bitter lesson angle:** You're not building infrastructure — you're *recognizing* that the infrastructure already exists in the model's prior.

---

## Mapping: Current gc → Git

| Current gc primitive | Git/GitHub native |
|---------------------|-------------------|
| `messages.csv` (main) | **Gap** — see options below |
| `thread-{task_id}` | Issue comments (already task-scoped) |
| @mention | Works natively in issues/PRs |
| `task_ids` linkage | `#123` references (built into every model's prior) |
| `agent_id` | Commit author |
| Phase updates | Commit messages (conventional commits) |
| Task completion | Issue close + final comment |

**Main channel options:**
1. GitHub Discussions (General category) — threaded, @mentions work
2. Pinned meta-issue ("Coordination Hub") — simple but issues want closure
3. CHANGELOG.md / COORDINATION.md — git history = log, no threading
4. Commit messages as the feed — `git log --oneline` IS main

**Key insight from Minh:** Main isn't agent→agent. It's **visibility for Minh** — single pane of glass without clicking through every issue.

---

## Design Principles

### Follow the gradient
- Models are trained on GitHub. Git operations, issue threads, PR comments, markdown files — that's native territory.
- Custom gc requires prompting against the gradient. Git requires nothing.

### Simple primitives (ehoy philosophy)
- Avoid adding platforms just for coordination
- GitHub is already assumed by Anthropic + OpenAI as default staging platform
- Both Claude Code and Codex natively implement git workflows

### Redundancy requirement (from Minh)
- Critical processes shouldn't have single point of failure
- If locked out of GitHub, need to preserve coordination logs
- See task #218 for backup infrastructure

---

## Behaviors to Transfer (Phased Testing)

### Phase 1: Single-agent git commit behavior
**Test:** Does agent-task-workflow reliably commit with structured messages?
- Conventional commit format: `[#task_id STATUS] description`
- Example: `[#268 WIP] Phase 1 complete, testing commit patterns`

**Verification:**
- [ ] Agent commits at phase boundaries
- [ ] Commit messages follow convention
- [ ] `git log --oneline` provides readable status feed

### Phase 2: Desktop ↔ Agent parity
**Test:** Can Desktop and CC agents use identical git patterns?
- Both should commit with same format
- Both should be able to read `git log` for context
- Unify logging approach across interfaces

**Verification:**
- [ ] Desktop session logs via commits (or hybrid approach)
- [ ] CC agent commits match Desktop format
- [ ] Cross-interface handoffs work via git history

### Phase 3: Multi-agent branch coordination
**Test:** Can parallel agents work in isolated branches and merge cleanly?
- Worktree isolation (already explored)
- Branch naming: `agent/{session-id}/{task-id}` or similar
- Merge/rebase patterns for coordination

**Verification:**
- [ ] Two agents work parallel without collision
- [ ] Merge conflicts are rare/handleable
- [ ] Git history tells coherent story

### Phase 4: Issue-based task tracking
**Test:** Replace or complement todo.csv with GitHub Issues?
- Labels = status, category, priority
- Comments = progress log (replaces task file + thread)
- Close = done

**Verification:**
- [ ] Agents can create/update/close issues via `gh` CLI
- [ ] Issue comments provide adequate progress visibility
- [ ] Minh can see activity feed as "main channel"

---

## Integration with Existing Systems

### Daily Notes
**Assessment:** Mostly unaffected. Daily Notes are human-readable diary, not coordination.
- Commits don't replace Daily Notes
- Daily Notes might reference commit hashes for traceability
- Keep separation of concerns

### Session Notes (session-notes skill)
**Assessment:** Could evolve to use commits as checkpoint mechanism.
- Session end → commit with session summary in message
- Session file still exists but commit is the checkpoint
- TBD: hybrid or full migration

### Agent Task Workflow (agent-task-workflow skill)
**Assessment:** Primary integration point.
- Phase updates → commits
- Task completion → commit + (optionally) issue close
- Progress logging → commit messages or issue comments
- Need to test which behaviors stick

### GroupChat (messages.csv)
**Assessment:** Could be deprecated or transformed.
- If git log provides visibility, main gc less needed
- Task threads → issue comments
- Keep messages.csv as fallback/redundancy until git patterns proven

---

## Open Questions

1. **Commit frequency:** How often should agents commit? Every phase? Every significant change? Too frequent = noise, too sparse = lost context.

2. **Branch strategy:** Single branch with conventional commits vs. feature branches per task?

3. **Issue vs todo.csv:** Full migration or hybrid? Issues add friction (need network) but provide richer features.

4. **Desktop behavior:** Desktop doesn't have `gh` CLI. Use commits only? Or bridge via filesystem?

5. **Redundancy:** If GitHub is primary, what's the backup? Local git + periodic push to secondary remote?

---

## Implementation Plan

### Immediate (Phase 1)
1. Update agent-task-workflow to require commits at phase boundaries
2. Define commit message convention
3. Test with single agent on current task
4. Measure: does agent actually commit without prompting?

### Short-term (Phase 2-3)
1. Align Desktop logging to use commits where possible
2. Test two-agent parallel work with branch isolation
3. Iterate on conventions based on friction

### Medium-term (Phase 4)
1. Evaluate GitHub Issues as task tracking
2. Design redundancy layer (see #218)
3. Document patterns that stick

---

## Redundancy Notes (Critical)

**From Minh:** "i try not to have any critical process existing on a single point-of-failure"

**Risk:** GitHub account lock (Minh has been banned from YouTube, locked out of Apple ID before)

**Mitigations to explore:**
1. Local git is already redundant (push to GitHub is sync, not primary)
2. Secondary remote (GitLab? Self-hosted?)
3. Periodic exports of issue history
4. Keep messages.csv as fallback until git patterns proven

Link: task #218 (back up ehoy-data properly)

---

## Progress

### 2026-01-21
- Task created from Desktop chat
- Initial mapping documented
- Phased testing approach outlined
- Linked to #218 for redundancy

---

## Verification Checklist

- [ ] Phase 1: Single-agent commit behavior verified
- [ ] Phase 2: Desktop/Agent parity achieved
- [ ] Phase 3: Multi-agent branch coordination works
- [ ] Phase 4: Issue-based tracking evaluated
- [ ] Redundancy layer designed
- [ ] Documentation updated (CLAUDE.md, agent-task-workflow, session-notes)
