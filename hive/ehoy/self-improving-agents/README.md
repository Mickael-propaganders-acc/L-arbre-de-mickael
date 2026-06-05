# Self-Improving Agents

Applied advice for kickstarting and refining agentic flywheels.

**Related task:** #59 — Research longer-horizon agent scaffolds + subagents + Claude Code advanced features

---

## Simon Willison: Frontloaded Spec + Ungameable Eval

**Source:** [Porting JustHTML from Python to JavaScript with Codex](https://simonwillison.net/2025/Dec/15/porting-justhtml/)

**Pattern:**
1. **Detailed plan at the beginning** — comprehensive spec of what needs to happen
2. **Clear definable difficult pass metric** — ungameable eval that agent can't fake
3. **Let it run until pass** — don't intervene, let agent iterate

**Quote from Minh:**
> "Yeah I would consider a full refactor like this roughly equal to a training arch innovation / fullstack production app. Detailed plan at the beginning + clear definable difficult pass metric is smart! Next time I'll think of more open-ended projects like this!"

**Application to ehoy:**
- Minh's habit: talk to Desktop in detail, get full understanding, then give Claude Code extremely detailed specs
- Extension: add an eval/verification step at the end that agent must pass before stopping
- Works well for bounded refactors, migrations, port projects

---

## Boris Cherny: Stop Hooks for Long-Running Tasks

**Source:** [Twitter thread](https://twitter.com/bcherny), [ralph-wiggum plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-wiggum)

**Quote:**
> "Claude consistently runs for minutes, hours, and days at a time (using Stop hooks)."

**Pattern:**
- When Claude stops, use a Stop hook to poke it to keep going
- Enables autonomous multi-hour/multi-day execution
- ralph-wiggum plugin: simple "keep going" nudge

**Application to ehoy:**
- Already have Stop hooks configured in `~/.claude/settings.json` for notifications
- Could add a "continue if not done" hook for long-running tasks
- Combine with Simon's pattern: frontload spec + keep-going hook + eval gate

---

## Combined Pattern: Spec → Hook → Eval

```
1. SPEC: Detailed natural language specification (Desktop brainstorm → Claude Code prompt)
2. HOOK: Stop hook that pokes agent to continue if task incomplete
3. EVAL: Ungameable pass metric that must succeed before agent truly stops
```

**When to use:**
- Bounded refactors with clear done state
- Migrations (Python → JS, library swap, etc.)
- Tasks where "keep trying" is safe (read-only verification, tests)

**When NOT to use:**
- Open-ended exploration (no clear eval)
- Tasks where retrying could cause harm
- Tasks needing human judgment mid-way

---

## SOP: Spec → Eval → Run

Combined pattern for Claude Code long-horizon tasks:

### Pre-flight Checklist (before sending to CC)

1. **Spec:** What should CC do? (detailed plan)
2. **Eval:** What command/check proves it worked?
   - Should be runnable by CC itself
   - Should be hard to fake (not just "did you do it?")
3. **Canary:** Include one task that exercises the new behavior

### Prompt Template Addition

At end of every CC prompt for behavior changes:

```
**Verification (run before reporting done):**
- [ ] [specific command that should pass]
- [ ] [specific command that should pass]

If any fail, debug and retry. Only report success when all pass.
```

### Example

For changelog migration task:
- **Spec:** Migrate changelog entries to archive, remove sections
- **Eval:** `grep -r "## Changelog" "hive/"` returns empty
- **Canary:** Mark #119 done using new flow

---

## Resources

- Boris Cherny's Claude Code talks/threads
- Simon Willison's blog (especially agent-related posts)
- `ehoy-data/claude app/` — Deep Research outputs (Practical Guidelines for AI Coding Agents, etc.)
- Anthropic's official Claude Code docs

---

## Practitioner Tips (Twitter)

### Plan Mode + Compaction (v2.1.3+)

**Source:** [@nummanali](https://x.com/nummanali/status/2010042788566720955)

> Claude Code v2.1.3 has solved the compaction issue. Auto compaction works very well if you start with Plan Mode and explicitly ask the model to make a Comprehensive To Do list. Plans and To Dos persist across compaction. Runtime was 52m 54s with beautifully written code.

**Pattern:** Start sessions with Plan Mode (`shift+tab`) and explicitly request a comprehensive to-do list. The plan/to-do structure survives auto-compaction, giving the agent persistent context for long tasks.

**Applied:** Added to `.claude/CLAUDE.md` Claude Code section + `agent-task-workflow.md` pickup phase.

---

### MCP Context Bloat Fix

**Source:** [@arlanr](https://x.com/arlanr/status/2008073415715065990)

> If you are skeptical about using MCPs in claude code due to their context bloat, try: `ENABLE_TOOL_SEARCH=true`

**Pattern:** Set `ENABLE_TOOL_SEARCH=true` in environment. Claude Code discovers tools dynamically instead of loading all MCP schemas upfront, reducing context consumption.

**Applied:** Added to `.claude/CLAUDE.md` Session Start section.

---

## Notes

*This folder collects patterns for making agents run longer, smarter, and more autonomously. Not a complete framework — just working notes from practitioners.*

---

## See Also

- **[self-improving-agent ClawHub skill](https://github.com/openclaw/skills/tree/main/skills/pskoett/self-improving-agent)** — OpenClaw skill (by pskoett) for capturing learnings, errors, and corrections to enable continuous improvement. Logs mistakes, user corrections, knowledge gaps, and feature requests to `.learnings/` markdown files. Installed on Carnie's workspace via ClawHub.
