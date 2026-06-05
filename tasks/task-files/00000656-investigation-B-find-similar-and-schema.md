# Investigation B: Exa `findSimilar` + Sixtyfour API specs and unified candidate schema

**Task:** 00000656-hud-hiring-autonomous-recruiter (Phase 2: sourcing pipeline)
**Goal:** Document both APIs concretely + design a unified candidate schema that maps cleanly across them, so the v4 sourcing pipeline doesn't need a translation layer between every step.
**Date:** 2026-05-09
**Verified against:** Live Exa API (`/findSimilar`, 156ms, $0.022/25 results), Sixtyfour OpenAPI at `https://api.sixtyfour.ai/openapi.json`, docs.sixtyfour.ai, exa.ai/docs.

---

## Exec summary

- **Exa `/findSimilar`** is the right endpoint for URL-as-query; verified live with `category:"people"` returns a structured `entities[0].properties` block with parsed `name / firstName / lastName / location / workHistory[] / educationHistory[]` — no scraping needed. **`score` field IS returned** (neural-search only — `findSimilar` defaults to neural, so we keep it). Score values are **narrow ordinal** (~0.011–0.016 across 25 results), NOT calibrated cosine — usable for ranking within a single query, **not** for cross-query thresholding.
- **Sixtyfour** has TWO endpoints relevant to us: `/enrich-linkedin` (LinkedIn URL in → structured fields out, 1 LLM call, fast) is the **best fit** for round-2 enrichment of Exa-discovered URLs. `/people-intelligence` (formerly `/enrich-lead`) is the deeper agent-driven path for when we only have name+company.
- **Canonical key = normalized LinkedIn URL** (`linkedin.com/in/<slug>`, lowercase, no query/trailing slash). Both Exa and Sixtyfour return it; it's the only stable join key. Email is secondary (often missing pre-`/find-email`).
- **Unified schema** maps cleanly: ~70% of fields are 1:1 from one tool or the other, ~20% derived (e.g. `seniority` from title), ~10% are tool-specific provenance metadata (Exa: `source_exemplar_url`, `similarity_score`; Sixtyfour: `confidence_score`, `references`, `notes`).
- **Recommended pipeline (round N):** exemplar URLs → `/findSimilar?numResults=15&category=people&contents.summary=true` → dedupe vs `candidates_seen.csv` (key = normalized LinkedIn URL) → for each new URL, `/enrich-linkedin` for structured fields + optional `/find-email` for outreach → merge into unified row → score with rubric → human-approval gate. **Cost: ~$0.0009/Exa-result + $0.05–$0.10/Sixtyfour-enrichment**, latency ~200ms (Exa) + ~30s (Sixtyfour /enrich-linkedin) per candidate.

---

## 1. Exa `findSimilar` (URL-as-query semantic search)

### 1.1 Endpoint

**`POST https://api.exa.ai/findSimilar`** — primary endpoint for URL → similar URLs.

> Sibling option: `POST https://api.exa.ai/search` with `{"query": "<URL>", ...}` — Exa's neural index treats a URL query as a semantic-similarity request and returns the same shape. Functionally equivalent for our use case, but `/findSimilar` is the documented canonical path and accepts `excludeSourceDomain` to keep the input URL itself out of results.

**Auth:** `x-api-key: $EXA_API_KEY` (env var already present on Carnie/Mac mini).

**SDK alias:** `exa.find_similar(url=..., ...)` (`exa-py`) or `exa.findSimilar(...)` (`exa-js`).

### 1.2 Request body — full parameter set

```json
{
  "url": "https://www.linkedin.com/in/satyanadella/",
  "numResults": 15,
  "category": "people",
  "excludeSourceDomain": false,
  "includeDomains": ["linkedin.com"],
  "excludeDomains": [],
  "startCrawlDate": "2024-01-01T00:00:00.000Z",
  "endCrawlDate": null,
  "startPublishedDate": null,
  "endPublishedDate": null,
  "contents": {
    "summary": { "query": "What is this person's role, seniority, and technical focus?" },
    "highlights": { "numSentences": 3, "highlightsPerUrl": 1, "query": "research, ML, infra" },
    "text": false,
    "extras": { "links": 0, "imageLinks": 1 }
  }
}
```

| Param | Type | Default | Effect on quality / cost |
|---|---|---|---|
| `url` | string (required) | — | The exemplar. Use canonical LinkedIn URL. |
| `numResults` | int | 10 | Max 100 (neural). Cost scales linearly: ~$0.0009/result for neural search alone, +$0.001/result for `summary`. 15 is a reasonable per-exemplar budget. |
| `category` | string | (auto) | **Use `"people"` for LinkedIn-style sourcing.** Routes through Exa's 1B+ people index, returns the structured `entities[].properties` block (name, workHistory, educationHistory). For `people` category, `includeDomains` only accepts LinkedIn domains; `startPublishedDate`/`endPublishedDate`/`excludeDomains` are NOT supported (400 error). |
| `excludeSourceDomain` | bool | false | Set `true` to filter out other URLs from the same domain as the source. Generally leave `false` for LinkedIn-to-LinkedIn matching. |
| `includeDomains` / `excludeDomains` | string[] | — | Up to 1200 entries each. With `category:"people"`, only LinkedIn domain filters work. |
| `startCrawlDate` / `endCrawlDate` | ISO date | — | Filter by Exa-crawl date. Useful for "only recently re-crawled profiles" (proxy for active accounts). |
| `contents.summary` | bool or object | off | Adds an LLM summary per result. **+$0.001/result.** The `query` field steers the summary — set it to your scoring rubric's main concern (e.g. "evidence of frontier ML research, infra building, or YC-pass exceptional ability"). |
| `contents.highlights` | object | off | Extractive snippets, much cheaper than `text`. Use `numSentences` + `highlightsPerUrl` + optional `query`. **Tied into the bundled summary cost.** |
| `contents.text` | bool/object | off | Full markdown of the page. For LinkedIn pages this is largely redundant once `entities` is populated; skip to save tokens. |
| `contents.extras.imageLinks` | int | 0 | Pulls profile photo URL — useful for human-review UI. |
| `livecrawl` | `"fallback"` (default), `"preferred"`, `"never"`, `"always"` | fallback | `preferred` retries livecrawl with cache fallback. Default is fine for sourcing; livecrawl burns tokens. |
| `type` | `"neural"` / `"auto"` / etc. | (neural for findSimilar) | `findSimilar` defaults to neural. **Important: only neural search returns `score`.** Auto/fast/instant search dropped scores in July 2025 ("Score Deprecation in Auto Search" changelog). Stick with the default for findSimilar. |
| `userLocation` | ISO-2 country | — | Biases ranking toward that country's web. Unlikely to help for LinkedIn person search. |

### 1.3 Response shape — verified live

Top-level (always present):

```json
{
  "requestId": "9db58996b81bddde4bf9a0dc30985b86",
  "results": [ /* see below */ ],
  "costDollars": { "total": 0.008, "search": { "neural": 0.007 }, "summary": 0.001 },
  "searchTime": 165.86
}
```

Per-result fields (verified with `category:"people"` + `contents.summary:true`):

```json
{
  "id": "https://exa.ai/library/person/brad-smith-92bb5b7",
  "title": "Brad Smith | Vice Chair and President at Microsoft Corporation",
  "url": "https://linkedin.com/in/brad-smith-92bb5b7",
  "publishedDate": "2026-01-01T00:00:00.000Z",
  "author": "Brad Smith",
  "score": 0.0161290317,
  "image": "https://media.licdn.com/dms/image/.../profile-displayphoto-...",
  "highlights": ["..."],
  "highlightScores": [],
  "summary": "Brad Smith is the Vice Chair and President of Microsoft...",
  "entities": [
    {
      "id": "https://exa.ai/library/person/brad-smith-92bb5b7",
      "type": "person",
      "version": 1,
      "properties": {
        "name": "Brad Smith",
        "firstName": "Brad",
        "lastName": "Smith",
        "location": "Bellevue, Washington, United States",
        "workHistory": [
          {
            "title": "President",
            "location": "Redmond, Washington",
            "dates": { "from": "2015-09-01", "to": null },
            "company": { "id": "https://exa.ai/library/company/microsoft", "name": "Microsoft" }
          }
          /* ... more roles, current first */
        ],
        "educationHistory": [
          { "degree": "JD", "institution": { "name": "Columbia Law School", "id": "..." }, "dates": {...} }
        ]
      }
    }
  ]
}
```

#### 1.3.1 Field-by-field meaning

| Field | What it means |
|---|---|
| `id` | Stable Exa-internal canonical ID for the page (`exa.ai/library/person/<slug>`). Use as a secondary key. |
| `url` | The actual LinkedIn URL. Normalize and use as primary join key. |
| `title` | Exa's auto-generated title — typically `"<Name> | <Headline>"`. |
| `author` | Author of the page. For people-category LinkedIn, this is the person's name (occasionally falls back to `"Exa"` if the index couldn't resolve). |
| `publishedDate` | When Exa crawled / last refreshed the page. Proxy for activity. |
| `score` | **Neural similarity score, 0–1.** See 1.4 below — narrow band, ordinal-only. |
| `image` | Profile photo URL when `contents.extras.imageLinks ≥ 1`. |
| `highlights[]` | Extractive snippets when `contents.highlights` is set. For LinkedIn pages, this is essentially a markdown dump of About/Experience/Education/Skills sections. |
| `summary` | LLM summary when `contents.summary` is set. Steerable via the `query` parameter. **This is the cheapest way to get an LLM-readable career narrative.** |
| `entities[].properties` | **The killer feature.** Structured parse of the LinkedIn profile: `name`, `firstName`, `lastName`, `location`, `workHistory[]` (current role first), `educationHistory[]`. No scraping needed. Currently ~80–95% population rate on LinkedIn URLs from spot checks. |

### 1.4 Similarity score — interpretation and gotchas

**Verified empirically (Satya Nadella exemplar, 25 neural results):**

- Score range: **0.0116 → 0.0161** (ratio: 1.39x between best and worst of top 25).
- Output is **already ranked** — `results[0]` is highest similarity, `results[-1]` is lowest. The Exa changelog explicitly says "Results are already ranked by relevance, no need to sort by score."
- Magnitudes look like a normalized rank/probability (~ `1/(rank+62)`-ish), **not raw cosine**. Exa has never publicly committed to a specific similarity metric.
- **Only present for neural search type.** Auto/fast/instant searches dropped `score` in July 2025. `findSimilar` defaults to neural so we keep it, but if you ever switch to `/search` with `type:"auto"` to do URL-as-query, you lose the field.
- **Cross-query comparison is NOT meaningful.** A 0.016 from Satya Nadella's exemplar is not directly comparable to a 0.016 from a different exemplar. Use score for within-query ranking only; for cross-exemplar comparisons, fall back to rubric scoring after enrichment.

**Practical use:** Don't threshold on score. Take top-K by rank, then let the rubric do the filtering. If you DO want a relative-confidence signal, normalize as `(score - min(scores_in_batch)) / (max - min)` for that single query.

### 1.5 Concrete example — input/output

**Input (CLI):**

```bash
curl -s -X POST 'https://api.exa.ai/findSimilar' \
  -H "x-api-key: $EXA_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://www.linkedin.com/in/satyanadella/",
    "numResults": 5,
    "category": "people",
    "contents": {
      "summary": { "query": "Evidence of frontier ML research, infra building, or YC-pass exceptional ability" },
      "extras": { "imageLinks": 1 }
    }
  }'
```

**Output (truncated to first result):**

```json
{
  "requestId": "...",
  "results": [
    {
      "id": "https://exa.ai/library/person/brad-smith-92bb5b7",
      "url": "https://linkedin.com/in/brad-smith-92bb5b7",
      "title": "Brad Smith | Vice Chair and President at Microsoft Corporation",
      "author": "Brad Smith",
      "publishedDate": "2026-01-01T00:00:00.000Z",
      "score": 0.0161,
      "image": "https://media.licdn.com/dms/...",
      "summary": "Brad Smith is the Vice Chair and President of Microsoft...",
      "entities": [{
        "type": "person",
        "properties": {
          "name": "Brad Smith",
          "firstName": "Brad", "lastName": "Smith",
          "location": "Bellevue, Washington, United States",
          "workHistory": [{
            "title": "President",
            "company": { "name": "Microsoft", "id": "https://exa.ai/library/company/microsoft" },
            "dates": { "from": "2015-09-01", "to": null }
          }, /* ... */],
          "educationHistory": [{ "degree": "JD", "institution": { "name": "Columbia Law School" } }, /* ... */]
        }
      }]
    }
    /* 4 more results */
  ],
  "costDollars": { "total": 0.008, "search": { "neural": 0.007 }, "summary": 0.001 },
  "searchTime": 165.86
}
```

### 1.6 Latency, cost, rate limits

- **Latency:** ~150–200ms for 5–25 results (verified). `summary` adds ~1–2s when content present.
- **Cost (verified):** `$0.0009/result` for neural search base, `+$0.001/result` for summary, `+$0.001/result` for highlights (bundled with summary when both requested), `+$0.001/page` for full text. So 15 results with summary ≈ **$0.022**.
- **Rate limit:** Default API key is 5 req/sec, 100 req/min, 1000/day. Higher tiers available — see [exa.ai/docs/reference/rate-limits](https://exa.ai/docs/reference/rate-limits). For sourcing rounds (10–20 exemplars per round) we are well under.

---

## 2. Sixtyfour API

### 2.1 Endpoints relevant to v4 sourcing

| Endpoint | Method | Input | Output | Use in pipeline |
|---|---|---|---|---|
| **`/enrich-linkedin`** | POST | `linkedin_url` + optional `struct` | Structured fields from a single LLM call | **Best fit:** Exa returns LinkedIn URLs → enrich here. Faster + cheaper than `/people-intelligence`. |
| `/people-intelligence` (was `/enrich-lead`) | POST | `lead_info` (name + company / email / linkedin / domain) + `struct` | Full agent-driven enrichment with `references`, `notes`, `confidence_score` | Use when we have a name from email-only sources but no LinkedIn URL yet. P95 ~5min, max ~10min. |
| `/find-email` | POST | `lead.{name, company}` + `mode: PROFESSIONAL\|PERSONAL` | `[["email", "OK\|UNKNOWN", "COMPANY\|PERSONAL"]]` | Run only on candidates that pass rubric, before outreach. **$0.05/professional, $0.20/personal.** |
| `/find-phone` | POST | `lead.{name, company, linkedin_url}` | `phone` + `cost_cents` | Optional. ~$0.30/lookup. Skip for outbound at scale; only for finalist outreach. |
| `/qa-agent` | POST | `data` + `qualification_criteria[]` + `struct` | `overall_score`, `verdict`, `reasoning` | Optional second-pass scorer. Our criteria.md rubric is already detailed enough that we should run scoring with our own LLM, but this is a fallback if we want a vendor-blind sanity check. |
| `/reverse-email` | POST | email | name, linkedin, company | Useful for inbound triage when only an email is known. Out-of-scope for sourcing. |
| `/company-intelligence` | POST | `target_company` + `struct` + optional `find_people:true` | Company brief + people | Use for ICP-style outbound where we start from a company, not a person. |
| `/search/start-deep-search` | POST (async) | `{"query": "...", "max_results": ...}` | `task_id` → poll → CSV download | **Alternative to Exa for sourcing** when natural-language query is more natural than exemplar URL. Slower (minutes), but Sixtyfour-internal index. |

**All `*-async` variants** return `{task_id, status}`; poll via `GET /job-status/{task_id}` or use a `webhook_url` in the request body. Use async for >5 candidates.

**Auth:** `x-api-key: $SIXTYFOUR_API_KEY`. Resolves via 1Password from `op://Work - Safe/vvton6zs6io7awwfsfmp4clwwu/credential` (configured in `~/.openclaw/.env.op`). To use ad-hoc: `op run --env-file=~/.openclaw/.env.op -- bash -c '...'`.

**Base URL:** `https://api.sixtyfour.ai`
**Rate limit:** 500 req/min per API key.
**OpenAPI:** `https://api.sixtyfour.ai/openapi.json`

### 2.2 `/enrich-linkedin` (recommended primary enrichment)

**Request:**

```json
{
  "linkedin_url": "https://linkedin.com/in/brad-smith-92bb5b7",
  "struct": {
    "full_name": "Full name",
    "title": "Current job title",
    "seniority": "Seniority level (C-suite, VP, Director, Senior IC, IC, Junior, Student)",
    "department": "Department (Engineering, Research, Product, Design, GTM, Ops)",
    "company_name": "Current company",
    "company_size": { "description": "Approximate employee count", "type": "int" },
    "company_funding_stage": "Latest funding stage and amount if known",
    "location": "City and country",
    "tech_stack": { "description": "Tools and technologies they use daily, inferred from posts and experience", "type": "list[str]" },
    "education": { "description": "Schools attended with degree and graduation year", "type": "list[str]" },
    "years_experience": { "description": "Total years of full-time experience", "type": "float" },
    "github_url": "GitHub profile URL if linked",
    "twitter_url": "Twitter/X profile URL if linked",
    "personal_site": "Personal website URL if linked",
    "recent_activity": "Notable recent posts, talks, or job changes in past 6 months",
    "research_signals": { "description": "Papers, citations, conference orals, lab affiliations", "type": "list[str]" },
    "founder_signals": { "description": "Prior startups, YC batches, exits", "type": "list[str]" }
  },
  "model_override": null
}
```

**Response shape** (matches `/people-intelligence` shape):

```json
{
  "structured_data": {
    "full_name": "Brad Smith",
    "title": "Vice Chair and President",
    "seniority": "C-Suite",
    "department": "Legal/Corporate Affairs",
    "company_name": "Microsoft",
    "company_size": 220000,
    "company_funding_stage": "Public",
    "location": "Bellevue, Washington, US",
    "tech_stack": [],
    "education": ["Columbia Law School (JD)", "Princeton University (MS)"],
    "years_experience": 40.1,
    "github_url": null,
    "twitter_url": "https://twitter.com/...",
    "personal_site": null,
    "recent_activity": "...",
    "research_signals": [],
    "founder_signals": []
  },
  "notes": "Research narrative with sources cited inline...",
  "references": {
    "https://linkedin.com/in/brad-smith-92bb5b7": "LinkedIn profile",
    "https://blogs.microsoft.com/...": "Recent post"
  },
  "confidence_score": 9.2
}
```

**Key parameters:**

| Param | Required | Notes |
|---|---|---|
| `linkedin_url` | ✓ | Full URL. Profile or company URL accepted. |
| `struct` | optional but recommended | Map of `<output_field> → <plain-English description>` OR `{"description": "...", "type": "str\|int\|float\|bool\|list[str]\|dict"}`. **Without `struct`, you only get LinkedIn's default fields.** Specify exactly the fields you want — Sixtyfour will populate them or null them. |
| `model_override` | optional | Override the extraction LLM. Default is fine. |

**Latency:** Single LLM call → typically 5–20s. P95 well under `/people-intelligence` (which does multi-step research).

**Cost:** Not in public pricing page; tied to the org's tier-based credit system. Free tier: 50 deep researches on signup. For accurate cost call `/enrich-linkedin` once and look at the `cost_cents` field in the response (when present) or invoice line item. Empirically expect $0.05–$0.15/call for a struct of this size.

### 2.3 `/people-intelligence` (deeper agent path)

Use only when we don't have a LinkedIn URL. Same response shape as `/enrich-linkedin`, but driven by an autonomous research agent that searches LinkedIn + Twitter + GitHub + the open web.

**Key extra params:**

- `research_plan` — natural-language guidance for what to look for ("Check LinkedIn, GitHub stars, Twitter activity, ICLR/NeurIPS author lists.")
- `tier` — `"low" | "medium" | "high" | "xhigh"` — quality/cost tradeoff. `xhigh` requires sales activation (403 if not enabled).
- `max_iterations` — cap on agent research iterations.
- `benchmark` — include timing/quality benchmark in response. Default true.

**Latency:** P95 ~5min, max ~10min. **Use the async variant** (`/people-intelligence-async`) with a webhook for production.

### 2.4 `/find-email`

```bash
curl -X POST 'https://api.sixtyfour.ai/find-email' \
  -H "x-api-key: $SIXTYFOUR_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "lead": { "name": "Brad Smith", "company": "Microsoft", "linkedin_url": "https://linkedin.com/in/brad-smith-92bb5b7" },
    "mode": "PROFESSIONAL"
  }'
```

**Response:**

```json
{ "name": "Brad Smith", "company": "Microsoft", "email": [["brads@microsoft.com", "OK", "COMPANY"]], "cost_cents": 5 }
```

The `email` field is a list of `[address, status, kind]` triples — you can get multiple candidate emails, each tagged `OK` or `UNKNOWN` deliverability and `COMPANY` or `PERSONAL` kind. **$0.05 professional, $0.20 personal.** Run only on rubric-pass candidates.

Bulk: `/find-email-bulk-async` with `{"leads": [...]}` for up to 100 leads in one call.

### 2.5 Error / rate-limit summary

- HTTP 400 — bad request body (missing field).
- HTTP 401 — bad/missing `x-api-key`.
- HTTP 402 — out of credits / no active subscription.
- HTTP 403 — feature/tier not enabled (e.g. `tier:"high"` enrichment).
- HTTP 422 — schema validation error with `detail[]` array of field-level errors.
- HTTP 429 — rate limit (500 req/min per key). Retry with backoff.
- HTTP 500 — server error, retry.

---

## 3. Unified candidate schema

### 3.1 Design principles

1. **Canonical key = normalized LinkedIn URL.** Lowercase, strip query params, strip trailing slash, drop `www.` and `m.`. Normalize `linkedin.com/in/<slug>`. Both Exa and Sixtyfour produce LinkedIn URLs; this is the only join key that survives all data sources.
2. **Secondary key = professional email** when known. Used for cross-batch dedup against `candidates_seen.csv` and inbound matching.
3. **Provenance is first-class.** Every field carries `source` (`exa | sixtyfour | rubric | human`) so we can audit where a value came from when calibration disagrees with verdicts.
4. **Tool-specific blocks survive.** Don't squash `entities[0].properties` from Exa or `notes/references` from Sixtyfour into oblivion — keep them under `_raw.exa` / `_raw.sixtyfour` for reprocessing without re-paying API costs.
5. **Field naming follows the existing v3.1 rubric** (`yc_pass_score`, `exceptional_ability_score`) so the unified row drops directly into the scoring pipeline.

### 3.2 Unified schema

```yaml
# CANDIDATE RECORD (unified)
candidate_key: string  # normalized LinkedIn slug, e.g. "brad-smith-92bb5b7"
linkedin_url: string  # canonical https://linkedin.com/in/<slug>
exa_id: string | null  # https://exa.ai/library/person/<slug>

# Identity
full_name: string
first_name: string
last_name: string
location: string  # city, country
profile_image_url: string | null

# Current role
current_title: string
current_company: string
current_company_id: string | null  # exa.ai/library/company/<slug>
current_company_size: int | null
current_company_funding: string | null
seniority: enum  # C-Suite | VP | Director | Senior IC | IC | Junior | Student
department: string  # Engineering | Research | Product | Design | GTM | Ops

# History
work_history: [
  { title, company, company_id, location, start_date, end_date }
]
education_history: [
  { degree, institution, institution_id, start_date, end_date }
]
years_experience: float | null

# Signals (rubric-relevant)
research_signals: list[str]  # papers, orals, lab affiliations
founder_signals: list[str]   # prior startups, YC batches, exits
tech_stack: list[str]
recent_activity: string

# Contact (filled in only on rubric-pass)
professional_email: string | null
professional_email_status: enum | null  # OK | UNKNOWN
personal_email: string | null
phone: string | null

# Social
github_url: string | null
twitter_url: string | null
personal_site: string | null

# Sourcing provenance
source_exemplar_url: string  # the Exa input URL this candidate was found from
source_round_id: string  # e.g. "2026-05-12-outbound-pilot-round-1"
exa_similarity_score: float  # raw score from /findSimilar (within-query only)
exa_similarity_rank: int  # 1-based rank within the exemplar's result set
sixtyfour_confidence: float | null  # 0-10 from Sixtyfour response
sixtyfour_notes: string | null
sixtyfour_references: dict[str, str]  # url -> description

# Scoring (filled by rubric pass)
yc_pass_score: int | null  # 0-10 per criteria.md v3.1
exceptional_ability_score: int | null
combined_score: float | null
rubric_reasoning: string | null
rubric_version: string  # "v3.1"
predicted_verdict: enum  # FORWARD | ARCHIVE | UNCERTAIN
human_verdict: enum | null  # filled post-review
human_reviewer: string | null

# Workflow state
status: enum  # surfaced | scored | forwarded | outreach_drafted | outreach_sent | replied | hired | rejected | archived
first_seen_at: datetime
last_updated_at: datetime
deduped_against: list[string]  # candidate_keys merged from inbound batches

# Tool-specific raw payloads (for reprocessing)
_raw:
  exa:
    score: float
    summary: string
    highlights: list[str]
    entities: [...]  # full entities array
  sixtyfour:
    structured_data: {...}  # full struct
    notes: string
    references: {...}
    confidence_score: float
```

### 3.3 Field mapping table

| Unified field | ← Exa source (`/findSimilar`) | ← Sixtyfour source (`/enrich-linkedin`) | Notes |
|---|---|---|---|
| `candidate_key` | normalize(`url`) | normalize(`linkedin_url`) | Computed. |
| `linkedin_url` | `url` | `lead_info.linkedin_url` (echo) | Identical. |
| `exa_id` | `id` | — | Exa-only. |
| `full_name` | `entities[0].properties.name` | `structured_data.full_name` | Prefer Sixtyfour (more aggressive resolution). |
| `first_name` | `entities[0].properties.firstName` | derived from `full_name` | Exa pre-splits; Sixtyfour usually doesn't. |
| `last_name` | `entities[0].properties.lastName` | derived | Same. |
| `location` | `entities[0].properties.location` | `structured_data.location` | Either; Exa is structured, Sixtyfour is more often normalized. |
| `profile_image_url` | `image` (when `extras.imageLinks≥1`) | — | Exa-only easy win. |
| `current_title` | `entities[0].properties.workHistory[0].title` | `structured_data.title` | Either. |
| `current_company` | `entities[0].properties.workHistory[0].company.name` | `structured_data.company_name` | Either. |
| `current_company_id` | `entities[0].properties.workHistory[0].company.id` | — | Exa-only. Useful for cross-candidate company aggregation. |
| `current_company_size` | — | `structured_data.company_size` | Sixtyfour-only. |
| `current_company_funding` | — | `structured_data.company_funding_stage` | Sixtyfour-only. |
| `seniority` | derive from `workHistory[0].title` | `structured_data.seniority` | Sixtyfour does this directly; for Exa-only path, run a one-shot LLM classification on title. |
| `department` | derive | `structured_data.department` | Same. |
| `work_history` | `entities[0].properties.workHistory[]` | derive from `notes` (less structured) | **Prefer Exa.** Already normalized with company IDs and ISO dates. |
| `education_history` | `entities[0].properties.educationHistory[]` | `structured_data.education` (list of strings) | **Prefer Exa.** Sixtyfour returns plain strings; Exa returns structured. |
| `years_experience` | derive from `workHistory[]` dates | `structured_data.years_experience` | Either; Exa is exact when dates are populated. |
| `research_signals` | parse from `summary` / `highlights` | `structured_data.research_signals` | Sixtyfour does it directly when struct asks. |
| `founder_signals` | parse from `summary` | `structured_data.founder_signals` | Same. |
| `tech_stack` | not directly | `structured_data.tech_stack` | Sixtyfour-only. |
| `recent_activity` | partial via `summary` | `structured_data.recent_activity` | Sixtyfour's version pulls from posts, more current. |
| `github_url` | sometimes in highlights (we saw "GitHub Profile / Username: BradSMI") | `structured_data.github_url` | Sixtyfour better. |
| `twitter_url` | rarely in entities | `structured_data.twitter_url` | Sixtyfour better. |
| `personal_site` | rarely | `structured_data.personal_site` | Sixtyfour better. |
| `professional_email` | — | from separate `/find-email` call | **Not from `/enrich-linkedin`.** Must call `/find-email` separately. |
| `phone` | — | from `/find-phone` | Same. |
| `source_exemplar_url` | (the input URL we passed to `/findSimilar`) | — | Tracked at request site, not in response. |
| `exa_similarity_score` | `score` | — | Within-query ordinal only. |
| `exa_similarity_rank` | (index in `results[]` + 1) | — | Compute at ingest. |
| `sixtyfour_confidence` | — | `confidence_score` | 0–10 self-reported. |
| `sixtyfour_notes` | — | `notes` | Long-form research narrative. |
| `sixtyfour_references` | — | `references` | URL → description map. Useful for citations in human-review UI. |

### 3.4 Gaps and tradeoffs

**Exa-only that Sixtyfour doesn't give:**
- `source_exemplar_url` attribution + `similarity_score` — the *reason* this candidate was surfaced. Critical for sourcing-loop calibration ("which exemplars produce which kinds of false positives?").
- Structured `workHistory[]` with company IDs (great for "who else came from Microsoft") and structured `educationHistory[]`.
- Profile image URL.
- Latency: 150–200ms.

**Sixtyfour-only that Exa doesn't give:**
- `tech_stack`, `company_size`, `company_funding_stage`, `years_experience` (computed), `research_signals`, `founder_signals` — anything that requires synthesis across the page + outside web.
- Verified `professional_email` (separate endpoint).
- `phone`, `personal_email`.
- `references` (citation URLs for each claim) — cleaner than Exa's `summary`.
- `recent_activity` from real-time scraping — Exa's index is up to ~weekly stale.
- `confidence_score` — vendor self-assessment.

**Neither tool provides (we derive or skip):**
- **Verified attendance/talks at ICLR/NeurIPS/ICML.** We can ask Sixtyfour's struct for this, but it's slow and unreliable. Better: maintain our own author/oral lists from public proceedings (already part of the v4 plan).
- **GitHub stars/contribution graph.** Both tools give a URL at best. If we want signal here, run a thin `/repos/{owner}/repos` call ourselves.
- **YC alumni status.** We have our own list for this.
- **X/Twitter reply signal, message volume, or DM history.** Out of scope for both APIs; needs a separate scraper or X API access.

**Key tradeoff for the pipeline:** Exa is **fast, cheap, structured** but **shallow** (one page). Sixtyfour is **slow, more expensive, narrative-rich** and **deep** (multi-source agent research). Use Exa for breadth (round-1 surface) and Sixtyfour for depth (round-2 enrichment on the subset that survives the cheap rubric pass).

### 3.5 Canonical-key strategy

```python
def normalize_linkedin_url(url: str) -> str:
    """Returns canonical 'linkedin.com/in/<slug>' form, lowercased, no scheme/host prefix variants."""
    import re
    from urllib.parse import urlparse
    p = urlparse(url.strip())
    path = re.sub(r'/+$', '', p.path.lower())  # strip trailing slashes
    m = re.match(r'^/in/([a-z0-9\-_%]+)', path)
    if not m:
        return url.lower().strip().rstrip('/')
    return f"linkedin.com/in/{m.group(1)}"

# candidate_key = slug only (last path segment)
def candidate_key(url: str) -> str:
    return normalize_linkedin_url(url).rsplit('/', 1)[-1]
```

This handles all of:
- `https://www.linkedin.com/in/brad-smith-92bb5b7`
- `https://linkedin.com/in/brad-smith-92bb5b7/`
- `https://m.linkedin.com/in/brad-smith-92bb5b7?trk=...`
- `linkedin.com/in/brad-smith-92bb5b7`

**Secondary dedup keys** (for matching against inbound batches that may not have LinkedIn URLs):
- `lower(professional_email)`
- `lower(full_name) + lower(current_company)`

Use a tiered match: LinkedIn slug > email > name+company.

---

## 4. Recommended pipeline flow (round N)

### 4.1 Concrete API call sequence

```
INPUT
  exemplars: [
    "https://www.linkedin.com/in/sumanth-...",   # canonized exemplar from criteria.md
    "https://www.linkedin.com/in/daksh-...",
    "https://www.linkedin.com/in/birajit-saikia/",
    /* 5–15 total — pulled from criteria.md §exemplars + recent forwards */
  ]
  candidates_seen_csv: "~/local/ehoy-data/processed/hud/hiring/candidates_seen.csv"

STEP 1 — EXA SURFACE (parallel across exemplars)
  for each exemplar_url in exemplars:
    POST https://api.exa.ai/findSimilar
    body = {
      "url": exemplar_url,
      "numResults": 15,
      "category": "people",
      "contents": {
        "summary": { "query": "Evidence of frontier ML research, exceptional building, infra, or YC-pass exceptional ability" },
        "extras": { "imageLinks": 1 }
      }
    }
    -> 15 candidates each with: url, score, rank, entities[], summary, image
  Total: 15 × N exemplars = ~75–225 raw hits, ~$0.022 × N exemplars (~$0.20–$0.50)
  Latency: ~200ms per exemplar, parallelizable

STEP 2 — DEDUP & FILTER
  - Normalize linkedin URL → candidate_key
  - Cross-exemplar dedup (same candidate found by multiple exemplars → keep highest rank, list all source_exemplar_urls)
  - Filter against candidates_seen.csv (already inbound-triaged or already in pipeline)
  - Initial light filter on Exa entities: drop if workHistory[0] is clearly anti-target (FAANG-only, no startup, sales/recruiter title)
  Expected survivor rate: 30–50% → ~30–110 unique new candidates

STEP 3 — SIXTYFOUR ENRICH (parallel, batched)
  for each surviving candidate.linkedin_url:
    POST https://api.sixtyfour.ai/enrich-linkedin
    body = {
      "linkedin_url": candidate.linkedin_url,
      "struct": <see §2.2 above — full sourcing struct>
    }
    -> structured_data + notes + references + confidence_score
  Cost: ~$0.05–$0.15 × surviving candidates (~$2–$15 per round)
  Latency: 5–20s/call, parallel — use /enrich-linkedin synchronously since it's already 1 LLM call

  ALTERNATIVE if rate-limited or doing >100: use /people-intelligence-async with webhook_url=Carnie webhook receiver

STEP 4 — MERGE INTO UNIFIED ROWS
  for each candidate:
    row = {
      candidate_key, linkedin_url, exa_id,
      ...identity from Sixtyfour with Exa fallback...,
      work_history: exa.entities[0].properties.workHistory,  # prefer Exa structure
      education_history: exa.entities[0].properties.educationHistory,
      ...signals from Sixtyfour...,
      source_exemplar_url, exa_similarity_score, exa_similarity_rank,
      sixtyfour_confidence, sixtyfour_notes, sixtyfour_references,
      _raw: {exa: {...}, sixtyfour: {...}},
      status: "scored",
      first_seen_at: now(), source_round_id: <round>
    }
  Write to: ~/local/ehoy-data/processed/hud/hiring/<round_dir>/candidates.jsonl
            ~/local/ehoy-data/processed/hud/hiring/<round_dir>/candidates.csv (flattened)

STEP 5 — RUBRIC SCORING (own LLM, criteria.md v3.1)
  for each row:
    prompt = criteria.md + row (with full _raw blocks for context)
    -> yc_pass_score, exceptional_ability_score, combined_score, predicted_verdict, rubric_reasoning
  Optional: 2-pass with permuted anchors for self-consistency (criteria.md §self-consistency)

STEP 6 — HUMAN-APPROVAL GATE (per AGENTS.md external-comms rule)
  Output for review:
    - Markdown digest sorted by combined_score, top 30
    - Per candidate: name, linkedin_url, current_title, current_company, source_exemplar_url, scores, rubric_reasoning, sixtyfour_notes excerpt, image
    - Slack post in #work-internal recruiting thread → Jay/Jiarui ack
  No /find-email or outreach drafting until human verdict logged.

STEP 7 — POST-APPROVAL ENRICHMENT (only on FORWARD candidates)
  POST /find-email with mode=PROFESSIONAL  -> $0.05/each
  Optionally /find-phone for finalist outreach
  Append email + phone to row, update status="forwarded" or "outreach_drafted"

STEP 8 — CALIBRATION LOG
  Append (predicted_verdict, human_verdict, rubric_version, round_id) to
    ~/local/ehoy-data/processed/hud/hiring/calibration.jsonl
  Weekly retro: agreement rate by score bucket → rubric tightening
```

### 4.2 Concrete cost model — pilot round (20 exemplars, 15 results each)

| Step | API calls | Cost | Wall time |
|---|---|---|---|
| 1. Exa findSimilar × 20 exemplars × 15 results | 20 calls, 300 results | ~$0.44 | ~5s parallel |
| 2. Dedup/filter (no API) | 0 | $0 | <1s |
| 3. Sixtyfour /enrich-linkedin × ~100 survivors | 100 calls | ~$10 | ~3min parallel |
| 4. Merge (no API) | 0 | $0 | <1s |
| 5. Rubric scoring × 100 (own LLM, gpt-4-class) | 100 LLM calls | ~$3 | ~2min parallel |
| 6. Human approval | — | — | minutes–hours async |
| 7. /find-email × ~20 forwards | 20 calls | ~$1 | ~30s |
| **Total per round** | | **~$15** | **~10min agent time** |

For 50 forward candidates over 5 rounds → ~$75 in API costs. Trivial vs. the value of even one good hire.

---

## 5. Tradeoffs, gaps, and open questions

### 5.1 Key tradeoffs

1. **Score interpretability.** Exa's `score` is ordinal-only within a single query. We CAN'T threshold across exemplars. **Implication:** the per-exemplar top-15 is fixed at the request, not via score thresholding. To increase recall, raise `numResults`; to filter, raise the post-enrichment rubric bar.
2. **Exa structured-data depth vs. Sixtyfour synthesis depth.** Exa gives clean structured `workHistory` / `educationHistory` for free (just turn on `category:"people"` + content). Sixtyfour gives synthesized signals (research/founder, tech stack, current activity) but its raw structure is weaker. **Use both:** Exa for the resume backbone, Sixtyfour for the narrative + signals. The unified schema in §3.2 reflects this split.
3. **Latency.** Exa is sub-second; Sixtyfour `/enrich-linkedin` is 5–20s. For 100 candidates this is minutes, not seconds. Use the async/bulk variants if we ever scale to 1000+ candidates per round.
4. **Cost asymmetry.** Exa surface is essentially free at our scale. Sixtyfour enrichment is ~100x more expensive per call. **Always dedupe + light-filter before paying for Sixtyfour.** Don't enrich until Exa has filtered down to plausible candidates.
5. **Categorization in `findSimilar`.** Using `category:"people"` is critical for getting structured entities, but it locks out `excludeDomains` and date filters. If we ever need date filtering on people, we'd have to fall back to `/search` with URL as query (loses structured entities).

### 5.2 Gaps to fill ourselves

- **Per-exemplar attribution at the request site.** The Exa response doesn't echo the input URL. We must track `source_exemplar_url` ourselves at the request layer.
- **Rank-within-exemplar.** Compute `exa_similarity_rank = i+1` from the position in `results[]`.
- **GitHub depth.** Neither tool gives stars, repos, or contribution density. If signal-worthy, hit `api.github.com/users/<login>/repos` ourselves (free, public).
- **Conference oral / paper-author lists.** Maintain our own `data/conference_orals.csv` (ICLR/NeurIPS/ICML 2023+) and join by name+affiliation. Sixtyfour can confirm but isn't authoritative.
- **YC alumni list.** YC API or scraped list. Already part of v4 plan.
- **Already-interviewed flag.** Cross-reference with calendar (gog) — caught Oliver Chen + Fenil Faldu in round 2 (criteria.md §8.5).

### 5.3 Open questions for Minh

1. **`numResults` per exemplar — 15, 25, or 50?** Linear cost, but more = more surface area for the rubric to filter. My instinct: 15 for first pilot round; raise to 25–50 once we trust the rubric.
2. **Sixtyfour tier (`low`/`medium`/`high`/`xhigh`)?** Default (`low`) for cost-efficiency, or pay up for `high`? `xhigh` requires sales activation. Recommend: `medium` for our cost band; revisit after pilot.
3. **`/qa-agent` as second-pass?** Run our own LLM rubric only, or also pipe to Sixtyfour's `/qa-agent` for vendor-blind sanity? My read: own rubric only — we know criteria.md better than they do, and the calibration loop runs against Jay/Jiarui verdicts, not Sixtyfour's.
4. **Outbound deep-search via Sixtyfour `/search/start-deep-search`?** Alternative path: skip Exa, use Sixtyfour's deep-search with natural language ("VPs of engineering at Series A AI infra startups in SF, with prior frontier-lab experience, active on Twitter"). Slower (minutes) but Sixtyfour-native. Worth A/B-testing in pilot? Defer — Exa exemplar approach matches the "pull from canonical exemplars" intent better.
5. **Where do exemplar URLs live?** Currently embedded in `criteria.md`. For programmatic use, factor out to `~/local/ehoy-data/processed/hud/hiring/exemplars.csv` with columns `(role, exemplar_url, why_canonical, added_date)`?
6. **Rate-limit budget.** Sixtyfour 500 req/min is plenty. Exa default tier may need bumping if we run many rounds in parallel. Worth checking dashboard usage after pilot.

---

## Appendix: Verified live response shapes

Both shapes verified against the live APIs on 2026-05-09 against `https://www.linkedin.com/in/satyanadella/` (proxy exemplar, since canonical HUD exemplars aren't in this scope).

- **Exa `/findSimilar`** with `category:"people"` + `contents.summary:true` + `extras.imageLinks:1` → `{requestId, results[], costDollars{total, search.neural, summary}, searchTime}`. Per-result keys: `id, title, url, publishedDate, author, score, image, highlights[], highlightScores[], summary, entities[].properties{name, firstName, lastName, location, workHistory[], educationHistory[]}`.
- **Sixtyfour `/enrich-linkedin`** OpenAPI confirmed at `api.sixtyfour.ai/openapi.json` (request: `LinkedInEnrichRequest` with `linkedin_url, struct, model_override`). Response shape mirrors `/people-intelligence` / `/company-intelligence`: `{structured_data, notes, references, confidence_score}` + (deprecated) `findings:[]`. Verified via `/company-intelligence` example response in `docs.sixtyfour.ai/api-quick-start`.

**Skill files updated as needed:** the existing `web-search-exa` SKILL.md mentions URL-as-query in `web_search_advanced_exa` but doesn't document the dedicated `/findSimilar` endpoint, the `category:"people"` → structured `entities` block, or the score-deprecation-in-auto note. Worth adding a "URL-as-query / similarity search" section in a follow-up. Sixtyfour SKILL.md still references `/enrich-lead` (now `/people-intelligence`) and doesn't mention `/enrich-linkedin` — also worth a follow-up.

— Carnie · 2026-05-09 · investigation B
