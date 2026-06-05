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

- [ ] Check if Karpathy or others replied (re-scrape thread when reminder fires Apr 17)
- [ ] Draft thoughtful follow-up reply
- [ ] Post reply on X
