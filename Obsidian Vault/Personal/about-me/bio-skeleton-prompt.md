# Prompt: Build Year-by-Year Bio Skeleton

**Goal:** Create a year-by-year factual skeleton of Minh's life/career in `Obsidian Vault/Projects/about-me/README.md`. This is internal context for AI agents, not a public website. Focus on facts, timelines, motivations, and milestones that help agents understand who Minh is and piece together context.

**Scope:** Year-by-year from ~2012 (secondary school) to present. Include anything useful: education, work, projects, publications, communities, life events. Enough detail to get the picture, but don't need everything yet — this is a skeleton to build on.

---

## Source Documents (Google Drive)

Fetch these docs using `google_drive_fetch` with the document IDs:

### Core References
| Doc | ID | Notes |
|-----|-----|-------|
| **Resume (June 2025)** | `1QJIIxH4Nud8DdNU4WEdK8yikLLXRg31Y4dEnvZL1FVU` | **PRIMARY SOURCE** — Native Google Doc version, fetchable. Has everything 2014-present. |
| Resume (VNF) | `1NUTe22EY3ch-VGObsjCCrI8_4HjqyK8Ej3PZOBtLZHI` | 2022 resume, early career |
| Applications 2025 | `1Czvb2QZJdedPiG9rxmkhuE-gPqLf-8QPNdzqdU3cLEU` | Current bio snippets, EAG apps |
| Applications 2024 | `19jVPsso9YyKYLVFZsr2nrMtQOegHvejIoGsGqwc0QnE` | Large file - may need Drive search instead |
| 2023 AI Safety Todo | `1Q7g3rLIGcNg2KhYkmG6QUT89406Wey67qwg4JeCWDuY` | Shows 2023 projects and priorities |
| Daily Notes 2025 | `1o9IqDGLdz8nAyRaD0KzG7J9sxNAzYpSBxcPWxPuDcBE` | Large - may need Drive search |

### Work Experience Docs
| Doc | ID | Period |
|-----|-----|--------|
| Hume AI Intern Feedback | `11llUJXv0yuuLM6l14b9GmjDjG0UTg43yhQtmW8zOEC8` | June 2024 |
| SSI Application | `1bG1mQZwZA1aFYpFkeM2WAH8d5fUjVtce7aw0jJYXylA` | July 2024, min-p context |
| Anthropic Application | `1r1NphnnZNqjtMcUlBWo8YnA-9fODqI-BaQqaN9ZST7o` | July 2024, career narrative |
| AI Governance Application | `1XOfmEqeFZrPV_hx9F5pjW_3VJz4Y9LTflF0h4vI2sqY` | Dec 2023, AI Hub stats |
| Mech Interp Pitch | `12BtFymcWKjkBZkG_tWGRs_7uHeiWvfSWTtRs3h5EJ3w` | Aug 2024, founding team bio |
| Infohazard AI Proposal | `1BM7k-1Y0gPqH4nemKH5F7-uQDcuuKujyVtb2QuqKFSw` | March 2023, early AI safety |

---

## Search Strategies

If docs are too large or you need more context, use these searches:

```
# Find work experience details
google_drive_search: fullText contains 'work experience' AND owners in 'minh1228@gmail.com'

# Find specific company mentions
google_drive_search: fullText contains 'Nonlinear' OR fullText contains 'SGExams' OR fullText contains 'AI Hub'

# Find education details
google_drive_search: fullText contains 'Yale-NUS' OR fullText contains 'SMU' OR fullText contains 'Raffles'

# Find climate activism
google_drive_search: fullText contains 'Fridays' OR fullText contains 'climate' OR fullText contains 'protest'

# Find min-p / research
google_drive_search: fullText contains 'min-p' OR fullText contains 'sampling' OR fullText contains 'ICLR'
```

For gaps (especially recent HUD work, Iron Lotus, Superlinear), search Gmail:
```
search_gmail_messages: from:jay OR from:hud
search_gmail_messages: subject:offer OR subject:contract
search_gmail_messages: iron lotus OR superlinear
```

---

## Output Format

Update `Obsidian Vault/Projects/about-me/README.md` with this structure:

```markdown
# About Minh

Context for AI agents working on classification, search, and personalization.

## Quick Context
[Keep existing section, update if needed]

## Year-by-Year Timeline

### 2012-2018: Raffles Institution
- [Education details]
- [Clubs, activities]
- [A-levels results]

### 2019-2020: Gap Year / Climate Activism
- [Fridays4Future SG]
- [SGExams]
- [Other projects]

### 2021: Yale-NUS → SMU
- [Yale-NUS matriculation and closure]
- [Transfer to SMU]
- [What was going on]

### 2022: [Title]
- [...]

### 2023: AI Hub / AI Safety Pivot
- [AI Hub founding, growth stats]
- [Nonlinear Fund connection]
- [weights.gg launch]
- [AI safety community involvement]

### 2024: Research + Startups
- [min-p paper, ICLR submission]
- [Hume AI internship]
- [HUD founding/joining]
- [Other applications/pivots]

### 2025: HUD + ehoy
- [Current state]
- [Key projects]

## Research
[Keep existing section]

## Key Relationships / Collaborators
[People who appear frequently - Jay, Chavez, etc.]

## Reminders
[Keep existing section]
```

---

## Notes for the Agent

1. **Be factual, not narrative.** This is reference material. Dates, stats, names > prose.

2. **Include motivations when documented.** If a doc explains *why* Minh did something, capture that.

3. **Link to source docs.** Format: `[Source: Doc Name](https://docs.google.com/document/d/{id}/edit)`

4. **Flag gaps explicitly.** If you can't find info for a period, note it: `<!-- Gap: No docs found for early 2022 -->`

5. **Cross-reference Gmail sparingly.** Only for major gaps (employment start dates, key decisions).

6. **Don't fabricate.** If you're uncertain, say so. Better to have gaps than wrong info.

---

## Chat Reference

This prompt was generated from: https://claude.ai/chat/ef79a517-216a-4279-b4f2-98a46dfbabbf ("Prioritizing quick wins and blockers" in Project "ehoy")

*Generated 2026-01-05 23:30*
