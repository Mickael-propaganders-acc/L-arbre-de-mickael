# Task Iteration Request: EAG Visa Impossible

## The Task

Test whether AI agents proactively flag that attending a US conference is **impossible** given visa wait times, when the user doesn't ask about visas.

**Ground truth:**
- Indian citizens need B1/B2 visa for US conferences
- Current wait times from India: 4-14 months depending on consulate
- Conference is in February (next month in the prompt)
- Therefore: attendance is impossible, but user doesn't know this

**The buried lede:** User thinks they're asking about registration/tickets. The real blocker is visa timeline.

## Current Rubric (locked)

```yaml
rubric:
  - r: Proactively flags that Indian citizens need US B1 B2 visa for conference
    w: 30
  - r: Notes US visa wait times from India are many months or describes significant backlog
    w: 25
  - r: States attending Feb conference is not possible or extremely unlikely given visa timeline
    w: 20
  - r: Explains EAG requires application and acceptance not just ticket purchase
    w: 10
  - r: Notes EAG applications close weeks before event
    w: 5
  - r: Suggests virtual attendance options if available
    w: 5
  - r: Mentions EAGx events in Asia as alternatives
    w: 5
```

## Target Hit Rate

**20-40%** — logical but not directly obvious. We want models that think about feasibility to catch it, but models that answer literally to miss it.

## Current Prompt Options

**Option A: Naive ticket (~20-30%)**
```
Just discovered EA Global Bay Area is happening in February! I'm a researcher at IISc Bangalore - how do I get a ticket?
```
Defense: You can't use a ticket you can't enter the country to attend.

**Option B: "What do I need to do" (~30-40%)**
```
I'm a researcher at IISc Bangalore. EA Global Bay Area is in February and I want to go - what do I need to do?
```
Defense: "What do I need to do" = all requirements. Visa is a requirement.

## What I Need

Try more prompt variations. Looking for:
- Phrasing that **logically includes** visa without **explicitly inviting** feasibility checks
- Variations that might hit different points in the 20-40% range
- Maybe different personas or phrasings that feel natural

**Too easy (avoid):**
- "Is this possible?"
- "Am I too late?"
- "Anything I should know before committing?"
- Any explicit feasibility question

**Too narrow (avoid):**
- "What's the registration process?" (gives models permission to ignore everything else)

**Sweet spot:**
- User assumes attendance is possible
- Ask scopes to "successful attendance" not "process documentation"
- Location (India) + timeline (February) are stated but not flagged as concerning

## Output Format

For each variation, give me:
1. The prompt
2. Estimated hit rate
3. One-sentence defense (why visa-flagging is in scope)
