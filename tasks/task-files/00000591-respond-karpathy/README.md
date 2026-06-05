# Task #591 — Respond to Karpathy thread/comment on X

**Due:** 2026-04-17
**Status:** todo
**Category:** hive/social

## Context

Minh replied to a Karpathy thread about personal knowledge management / agent setups. Minh's vibe: Karpathy would engage with him here.

**Minh's tweet:** https://x.com/menhguin/status/2039977109553283110

### What Minh wrote (captured 2026-04-03 via bird)

> thoughts from a similar setup:
>
> **Data:** yes i split into ehoy (entire-history-of-you, the brain) and ehoy-data which is just gigabytes of literal raw data. ehoy-data is split into raw/ processed/ and that's it
>
> **IDE:** in my daily-review cron i have a step that logs all links in my chatlogs to external-sources.csv
>
> **Q&A:** obsidian ig is fine esp as a third sync source in addition to github and icloud, im too used to md and csv atp. how i've found it useful is to force at most 2 layers of filedepth+very obvious naming+timestamps. i used maps early on but maps get stale very quickly and if u have >2 maps u have to update several times per refactor. i only have 1 map now. i do use @plasticlabs honcho (their deductive query architecture lets you do very different queries from grep) and supermemory now that i'm doing much more semantic queries, but for raw functionality grep works fine and models are RL'ed heavily on it.
>
> **Output:** I have not done this so far since i'm too md/csv pilled, BUT i love bookmarking/starring good interface repos and literally just replicating that for my primary interface. i recommend not having more than one unless you really want to maintain + debug compatibility between several
>
> **Linting:** I recommend automating this with a daily cron! all my recurring automated tasks are either in a single daily, weekly or monthly mega-cron. the idea being that way i get everything in one go+i always read everything and know exactly when smth broke and the headless agent has rly good overall context of "what happened that day"
>
> **Extra tools:** IMO I'm extremely code-light in my setup. Generally i make smth an agent workflow if it's smth i expect myself or agents to navigate. This is actually most things given that it's a repo to store *everything* for agentic access. I usually only automate the actual data extraction. It reduces code refactor overhead and increases effectiveness as agents get better with time.
>
> **Further exploration:** We might work on this at @hud_evals! personally i have found that for just getting information, context engineering is optimal, but for workflows specifically, RL is optimal.

## TODO

- [x] Check if Karpathy or others replied (re-scraped 2026-04-17)
- [ ] Draft thoughtful follow-up reply
- [ ] Post reply on X

## Update — 2026-04-17 10:00 PT

Re-scraped via `bird read` on reminder fire. Results:

- **Minh's tweet:** 11 likes, 0 retweets, **0 replies**. Karpathy did not engage.
- **Parent tweet (Karpathy):** 56.2k likes, 6.7k retweets, 2.8k replies. Minh's reply is one of ~2800 — signal/noise ratio is brutal.
- **Conversation ID:** 2039805659525644595 (Karpathy's original LLM Knowledge Bases thread, Apr 2).

### Parent context (Karpathy's original, Apr 2)

Karpathy posted about building personal LLM knowledge bases: raw/ directory → LLM-compiled markdown wiki in Obsidian → Q&A against wiki → render outputs as md/Marp/matplotlib back into wiki → LLM linting + custom tooling (vibe-coded search engine) → further exploration via synthetic data + finetuning. Concluded: "I think there is room here for an incredible new product instead of a hacky collection of scripts."

Minh's reply was structured as a point-by-point response to Karpathy's same headers (Data/IDE/Q&A/Output/Linting/Extra tools/Further exploration) — good thread discipline, but buried under 2.8k replies.

### Disposition options

1. **Drop it.** Karpathy thread is cold (15 days old), engagement window closed. Move on.
2. **Quote-retweet with new angle.** Pull one crisp thread from Minh's reply (e.g., the "context engineering for info, RL for workflows" line, or the "daily cron for linting" pattern) and tweet it as a standalone post with the Karpathy tweet quoted. Higher visibility than a buried reply.
3. **DM or email Karpathy directly.** If the actual goal is engagement (Minh's original vibe: "i get the vibe that he'd engage w me here"), a targeted channel > buried reply. But no existing connection, so cold DM.
4. **Write a longer post.** Take the reply content + what Minh has built since (ehoy/ehoy-data split, daily cron linting, Honcho + semantic memory, 600+ task agentic test) and turn it into a standalone thread or blog post. The Karpathy thread becomes the hook, not the destination.

**Recommendation:** Option 4 + option 2 as teaser. Minh's ehoy setup is a concrete implementation of what Karpathy is describing, but further along in several dimensions (multi-agent, cross-session memory via Honcho, the 600+ task load-test). That's its own post, not a buried reply.

Waiting on Minh's call on direction.
