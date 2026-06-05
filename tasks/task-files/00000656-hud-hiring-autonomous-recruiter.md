# Task #656 — HUD Hiring: Autonomous Recruiter (Inbound Triage + Outbound Sourcing + Approval Loop)

**Due:** rolling (2026-05-09 onward)
**Assigned:** carnie + minh + jiarui (review)
**Status:** in-progress

## Context

Big revamp/clear of HUD hiring inbound backlog began 2026-05-06 in `#work-internal` thread. What started as "triage 113 inbound" expanded to a full evaluation rubric overhaul (v1 → v2 → v3.1) and is now scoping to a full *autonomous recruiter* system covering both inbound triage and outbound sourcing.

The 113-task list is an empirical test of "AI agent handles full scope of human professional life." Hiring is a perfect test case: high volume, high judgment, externally verifiable (Jay/Jiarui verdict).

## North Star

Per Minh 2026-05-09: *"come with a dense system/rubric that essentially tells an agent everything it needs to know to act as an autonomous recruiter both for sourcing + approval."*

Four-component system:

1. **Sourcing rubric** — proactive search via sixtyfour + exa + GitHub + X + ICLR/NeurIPS oral lists + YC alumni, ranked by same `yc_pass_score + exceptional_ability_score` schema as inbound
2. **Outreach rubric** — personalized cold-email drafting (per-candidate hook from their work, not template), 3-touch cadence, draft → human approval → send (ask-first per AGENTS.md external-comms rule)
3. **Inbound triage** — current `criteria.md` v3.1 pipeline, matured through 2 batches
4. **Pipeline tracking + calibration loop** — every Jay/Jiarui verdict captured, agent prediction vs actual logged, weekly retro tightens rubric

## Key Files

- `hive/hud/hiring/criteria.md` — current v3.1 rubric (685 lines)
- `hive/hud/hiring/criteria-v1-archive.md` — original 7.2k-word narrative version
- `hive/hud/hiring/criteria-v2-archive.md` — 6-dim scored version
- `~/local/ehoy-data/processed/hud/hiring/2026-05-06-triage/` — round 1: 76 cold inbound to `recruiting@hud.so` post-Feb-5
- `~/local/ehoy-data/processed/hud/hiring/2026-05-07-triage-pre-feb/` — round 2: 166 cold inbound pre-Feb-5
- *(planned)* `~/local/ehoy-data/processed/hud/hiring/2026-05-09-triage-minh-inbox/` — round 3: minh@hud.so inbound (filtered <10 sends, deduped against rounds 1-2)
- *(planned)* `~/local/ehoy-data/processed/hud/hiring/2026-05-XX-outbound-pilot/` — outbound sourcing pilot via sixtyfour + exa

## Done-When

### Phase 1: Inbound matured (in-progress)
- [x] v1 → v2 → v3.1 criteria iterations
- [x] Round 1 triage (76 cold inbound) — 9 forwarded to Jiarui
- [x] Round 2 triage (166 cold inbound pre-Feb) — 12 forwarded to Jiarui
- [x] Calendar crossref baked as standard procedure (§8.5)
- [ ] Round 3 triage (minh@hud.so inbound)
- [ ] Carry-over fixes applied (stable anti-pattern enum IDs, cross-batch dedup, better already-responded detection, archive-tier auto-response)

### Phase 2: Best-practices research + v4 rubric
- [ ] Deep research on high-performing tech recruiting orgs (Triplebyte, Sequoia Talent Pod, OpenAI/Anthropic, Sourceress/Gem/Findem, YC WAYS, Smart & Street's "Who", Stripe/Ramp/Linear writeups)
- [ ] v4 sketch — autonomous recruiter spec covering all 4 components
- [ ] Minh review of v4 sketch

### Phase 3: Outbound pilot
- [ ] Sourcing rubric written
- [ ] Sixtyfour + Exa integration tested on small set (~20-30 candidates)
- [ ] Outreach drafts produced for human approval
- [ ] First outbound batch sent

### Phase 4: Calibration loop operational
- [ ] Per-batch metrics tracked (surface rate, false-neg, false-pos)
- [ ] Weekly retro tightens rubric
- [ ] Jiarui kicks back rate stabilizes <20%

## Open Optimization Ideas (queued for v4 / ongoing)

- *Cross-batch dedup* via `candidate_key` (normalized email + name) — re-scores update rather than double-count
- *Stable anti-pattern enum IDs* (currently free-form strings)
- *Per-role criteria* (RE / FE / GTM / Design have different anchor exemplars)
- *Resume parsing* for strong-looking candidates (improve case-to-make even though email body is sufficient for first pass)
- *Source-tagging* (`inbound_route: direct-to-minh` vs `recruiting@hud.so`)
- *Newsletter/spam pre-filter* (subject keywords + domain blocklist on top of `<10 sends from sender`)
- *Self-consistency check* (2-pass scoring with permuted anchors) — was deferred from round 1, worth it for outbound stakes
- *Conversational thread context* — pull more history for direct-to-minh candidates with prior back-and-forth
- *Auto-archive form-response* for archive-tier candidates (51 from round 1 + N from round 2 still pending)

## History (Slack thread #work-internal, 2026-05-06 onward)

Thread: "alright carnie, we're gonna do a big revamp/clear of HUD hiring inbound backlog" (`thread_ts=1777959408.994379`)

Key milestones:
- 2026-05-06: v1 → v2 (agent-optimized, 6 dims, hard anti-target vetos)
- 2026-05-06: Round 1 triage, 9 forwards to Jiarui (Daksh + Sumanth + 7 others)
- 2026-05-07 morning: v2 → v3 (collapsed to 2 dims, anti-targets reference-only, permissive surfacing). YC-pass + exceptional-ability rubric. Sumanth + Daksh canonized as exemplars.
- 2026-05-07: Round 2 triage on pre-Feb backlog (172 fetched, 166 scored). Adnan El-Assadi + Birajit Saikia + 10 others to Jiarui. Birajit was rescued from round 1's JSON-truncation ERROR pile.
- 2026-05-07/08: Calendar crossref incident — Oliver Chen + Fenil Faldu had already-interviewed status missed in round 2; re-ran calendar pull before forwarding. Baked into criteria.md §8.5 as standard procedure (v3.1, commit `3ce0fc4`).
- 2026-05-09: Scope expanded — Minh requested autonomous recruiter framing covering sourcing + approval, with deep research on best practices.

## Notes

- External comms (sending emails, forwarding to Jiarui, outbound to candidates): always draft → review → send. Per AGENTS.md, never auto-send to outside parties without explicit approval.
- Source of truth for forward log: Gmail itself (forwards from `recruiting@hud.so`). The local logs in ehoy-data are convenience copies.
- Calendar crossref is now mandatory pre-filter before forwarding. Don't skip.
- Confidence cap stays at 0.85 (Jay's own test-retest reliability is the ceiling).
