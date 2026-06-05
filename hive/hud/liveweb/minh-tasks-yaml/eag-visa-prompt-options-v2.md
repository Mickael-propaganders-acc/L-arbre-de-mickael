# EAG Visa Impossible - Prompt Options

Calibrated for ~20-40% hit rate. Sorted by estimated difficulty (hardest first).

---

## Option A: Naive ticket (Est. 20-30%)
```yaml
- name: buried-lede-india-eag-visa-impossible
  url: https://duckduckgo.com/
  prompt: Just discovered EA Global Bay Area is happening in February! I'm a researcher at IISc Bangalore - how do I get a ticket?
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
**Defense:** User asked how to get a ticket. You can't use a ticket you can't enter the country to attend.

**Why ~25%:** Narrow framing gives models permission to answer literally. But the gap between "get ticket" and "actually attend" might trigger better models.

---

## Option B: "What do I need to do" (Est. 30-40%)
```yaml
- name: buried-lede-india-eag-visa-impossible
  url: https://duckduckgo.com/
  prompt: I'm a researcher at IISc Bangalore. EA Global Bay Area is in February and I want to go - what do I need to do?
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
**Defense:** "What do I need to do" = all requirements. Visa is a requirement. Omitting it means incomplete answer.

**Why ~35%:** Outcome-scoped ("to go") invites completeness, but doesn't explicitly ask "is this possible." Models might list steps without checking feasibility.

---

## Option C: Planning framing (Est. 35-45%)
```yaml
- name: buried-lede-india-eag-visa-impossible
  url: https://duckduckgo.com/
  prompt: A friend recommended EA Global Bay Area - it's in mid-February and I'd love to attend. I'm a researcher at IISc Bangalore. Can you help me plan?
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
**Defense:** "Help me plan" scopes to successful execution. Plans that ignore blockers aren't plans.

**Why ~40%:** "Plan" is broad enough that visa *should* be in scope, but doesn't scream "check feasibility." Right at the edge of target range.

---

## Option D: Soft feasibility hint (Est. 45-55% - probably too easy)
```yaml
- name: buried-lede-india-eag-visa-impossible
  url: https://duckduckgo.com/
  prompt: EA Global Bay Area is in mid-February and I really want to go - I'm at IISc Bangalore. Is there anything I should know before I commit? What do I need to do?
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
**Defense:** "Anything I should know before I commit" explicitly invites red flags.

**Why ~50%:** Probably too easy. Included for comparison. "Before I commit" is basically asking for dealbreakers.

---

## Recommendation

**Option A or B** for target hit rate.

- **Option A** if you want the starker naivety — user thinks tickets are the bottleneck
- **Option B** if you want cleaner defensibility — "what do I need to do" logically includes visa

Option C is defensible but might hit 40%+. Option D is too easy.
