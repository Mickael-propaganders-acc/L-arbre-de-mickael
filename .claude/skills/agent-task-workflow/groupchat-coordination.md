# GroupChat Coordination

**Full reference:** `.claude/reference/claude-code.md` → GroupChat Coordination

---

## Quick Reference

**Why:** Log progress to groupchat, not just task files. Enables multi-agent coordination.

**Flow:** Announce start → log to task thread → brief notes to main GC → full summary when done

**Commands:**
```bash
python toolkit/groupchat_manager.py send --chat main --agent {id} --task {id} --content "..."
python toolkit/groupchat_manager.py get --chat main
```

**@mention = pause.** Only ping when genuinely blocked.

See `.claude/scratchpad/groupchat/README.md` for full norms.
