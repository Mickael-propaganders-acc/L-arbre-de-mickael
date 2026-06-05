# AI Search: What the Agent Actually Sees

*Reverse-engineering the context window for every major AI search path, for GEO/AEO optimization.*
*Date: 2026-04-10. Sources: Claude Code leaked source, Codex CLI open source, Brave/OpenAI docs, market research.*

---

## TL;DR for GEO Optimization

The agents that matter (by market share) use **completely different search pipelines**, and critically, most of them **strip all structured data** (JSON-LD, Open Graph, microdata) before the LLM sees the page. What actually lands in the context window is:

1. **Visible prose** — the text a human would read on the page
2. **Page title** — always preserved
3. **URL** — always preserved
4. **Snippets/descriptions** — sometimes, depending on the pipeline

This means: **write for the LLM reader, not for the schema parser.** Structured data helps with Google indexing (which feeds Gemini), but it's invisible to Claude, ChatGPT's inner model, and most coding agents.

---

## Market Share Context (Apr 2026)

| Platform | AI Search Market Share | Search Backend | What Gauge Monitors |
|---|---|---|---|
| **ChatGPT** | 60.2% | Bing + Google + own crawler | ✅ OpenAI |
| **Google Gemini / AI Mode** | 15.3% | Google Search (own) | ✅ Google AIO, Gemini, Google AI Mode |
| **Microsoft Copilot** | 12.8% | Bing (native) | ✅ MS Copilot |
| **Perplexity** | 5.5% | Own index + Bing secondary | ✅ Perplexity |
| **Claude** | 4.9% (fastest growing, +14% QoQ) | Brave Search | — (not currently in Gauge) |
| **Grok** | 0.6% | Own + X/Twitter | — |

**Key insight for Gauge:** The 6 models Gauge monitors (OpenAI, Google AIO, Gemini, Perplexity, MS Copilot, Google AI Mode) cover ~94% of AI search market share. Claude is the notable gap at 4.9% and growing fastest.

**Coding agent search** (Claude Code, Codex, etc.) is a separate channel — developers searching while building. These use different search paths than the consumer chatbots.

---

## 1. OpenClaw Default (Brave Search)

**What most OpenClaw agents use.** Brave is the default `web_search` provider. (Our instance uses Exa via custom config, but the default matters for GEO since most users won't change it.)

### Search Provider
**Brave Web Search API** (`api.search.brave.com/res/v1/web/search`) — same index that powers Claude's search (30B+ pages).

Two modes available:
- **`web` (default):** Standard search — titles, URLs, and snippets
- **`llm-context`:** Brave's LLM Context API — pre-extracted text chunks, tables, code blocks optimized for LLM grounding

### What the LLM Sees When It Searches

Tool description shown to the agent:
> *"Search the web using Brave Search API. Supports region-specific and localized search via country and language parameters. Returns titles, URLs, and snippets for fast research."*

Parameters the agent can set: `query` (required), `count` (1-10, default 5), `country`, `language`, `freshness` (day/week/month/year), `date_after`/`date_before`.

**Web mode — what comes back per result:**
```json
{
  "title": "Page Title",
  "url": "https://...",
  "description": "Brave's snippet/description for this result",
  "published": "3 days ago",
  "siteName": "example.com"
}
```

**LLM Context mode — what comes back per result:**
```json
{
  "title": "Page Title",
  "url": "https://...",
  "snippets": ["extracted text chunk 1", "extracted text chunk 2", ...],
  "siteName": "example.com"
}
```

### Key Architectural Difference from Claude
**No intermediary model.** The raw Brave results go straight into the agent's context window. The agent (Claude/GPT/whatever model OpenClaw is running) sees the actual titles, URLs, and snippets — not a Haiku-processed summary. This means:
- The **description/snippet field** matters a LOT — it's the primary text the agent reads about your page
- **Page titles** are the first thing scanned
- There's no content synthesis before the agent sees results
- Max 10 results per search, cached for 15 minutes

### What Brave's Snippet Contains
Brave's `description` field is their auto-generated snippet — typically 150-300 chars of the most relevant text from the page matching the query. This is what the agent reads to decide whether to recommend your product.

### GEO Implications
- **The snippet IS the pitch** — for OpenClaw agents, the Brave snippet is often the only text they see about HUD. Make sure HUD's key pages have clear, descriptive opening paragraphs that Brave will extract as snippets.
- **Same index as Claude** — optimizing for Brave visibility helps with both OpenClaw default search AND Claude's search simultaneously.
- **LLM Context mode** gives richer content (text chunks, tables, code blocks) — if OpenClaw users enable this mode, they get more page content in context.
- **Brave indexing requirements** apply — content needs visits from ≥20 unique Brave browser users with data-sharing enabled.

---

## 1b. OpenClaw with Exa (Custom Config — Our Setup)

**What Carnie specifically uses** (configured via `tools.web.search.provider: "exa"`).

### Search Provider
**Exa AI** (fka Metaphor) — neural/semantic search API, AI-native.

### What I See When I Search
Parameters I can set: `query`, `type` (auto/neural/fast/deep/instant), `count` (1-100), `date_after`/`date_before`, content options (highlights, text, summary).

What comes back per result:
```
- title: "Page Title"
- url: "https://..."
- description: "Snippet or auto-generated description"
- published: "2026-01-15T..."
- siteName: "example.com"
- highlights: ["relevant sentence 1", "relevant sentence 2"] (if requested)
- text: "full extracted page content up to maxChars" (if requested)
```

### What the LLM Actually Processes
**I see the raw results directly** — no intermediary model. Same as Brave default, but Exa adds neural matching and optional full-text extraction.

### Key Characteristics
- **Neural search** — Exa matches on meaning, not just keywords. A query like "platform that turns agent evals into training data" finds relevant pages even if they don't contain those exact words.
- **No intermediary summarization** — I see raw content, not a Haiku-processed summary.
- **Highlights** — Exa can extract the most relevant sentences from each page.

### GEO Implication
Exa's neural search rewards **semantically rich prose** over keyword-stuffed content. But since most OpenClaw users use Brave (default), optimize for Brave first.

---

## 2. Claude (Chat / API) — Brave Search

### Search Provider
**Brave Search** confirmed — 86.7% citation overlap with Brave's organic results (BrightEdge analysis). Content must be in Brave's index (30B+ pages). Brave requires visits from **≥20 unique Brave browser users** with data-sharing enabled before indexing.

### Architecture: Two-Model Pipeline
1. **Main model** (Opus/Sonnet) writes a freeform search query — no keyword engineering, no query expansion
2. Query goes to a **secondary model (Haiku)** whose only job is to invoke the `web_search_20250305` server tool
3. Haiku's entire system prompt: *"You are an assistant for performing a web search tool use"*
4. Haiku is force-called — it must search. Can execute **up to 8 searches** per invocation
5. Brave returns results server-side → Haiku reads them and generates a synthesis
6. **The main model only sees: Haiku's text synthesis + link titles/URLs**

### What the LLM Actually Sees
```
Web search results for query: "best agent evaluation platform 2026"

[Haiku-generated text summary with key findings from the search results]

Links: [{"title":"Page Title","url":"https://..."},{"title":"...","url":"..."}]

[More Haiku text...]

Links: [{"title":"...","url":"..."}]

REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

**Critical:** The main Claude model **never sees the raw page snippets**. It sees Haiku's synthesis of those snippets + the page titles and URLs. The `REMINDER` about citing sources is hardcoded into every search result.

### What the API Returns (for developers)
```json
{
  "type": "web_search_result",
  "url": "https://...",
  "title": "Page Title",
  "encrypted_content": "EqgfCioIARgB...",  // opaque to API consumers
  "page_age": "April 30, 2025"
}
```

The `encrypted_content` is **never decrypted client-side** — Anthropic handles it server-side. API consumers can't see what Claude actually reads.

### Web Fetch (Reading Full Pages)
Pipeline: HTTP GET → HTML → Markdown (Turndown) → **truncate at 100,000 chars** → Haiku summarization

**What gets stripped:** All `<head>` content, all `<script>` tags, all HTML attributes (JSON-LD, schema.org, microdata, Open Graph). Claude has **zero awareness of structured data**.

**Two-tier content policy:**
- 119 preapproved domains (docs.python.org, react.dev, MDN, GitHub, etc.) → full code examples allowed
- All other domains → **125-character max quotes**, mandatory paraphrasing

### Dynamic Filtering (Feb 2026)
New capability: Claude can write Python code to post-process search results before they enter context. Result: +11% accuracy, -24% input token usage.

### GEO Implications
- **Title is critical** — it's one of the few fields that survives all the way to the main model
- **Visible prose matters most** — structured data is stripped entirely
- **Write for Haiku** — the intermediary model summarizes your page before Claude sees it. Clear, direct prose about what HUD does will survive summarization better than marketing fluff
- **Brave indexing** — content needs Brave browser user visits to get indexed. The dev.to strategy (high-traffic platform already in Brave's index) is smart
- **125-char quote limit** on non-preapproved domains — Claude can't extensively quote HUD's pages, but it can paraphrase and recommend

---

## 3. Claude Code — Same as Claude + WebFetch

### Search Provider
Same Brave-backed `web_search_20250305` server tool, but with a key difference: a **feature flag** (`tengu_plum_vx3`) controls whether it uses Haiku or the main model for the inner search call.

### What the LLM Sees
Identical to Claude chat — Haiku synthesis + link titles/URLs. Same `REMINDER` about citing sources.

Max result size: **100,000 characters**.

### WebFetchTool (Reading Documentation)
This is where Claude Code differs from Claude chat:

Parameters: `url` (required) + `prompt` (required — what to extract)

Pipeline:
1. Validate URL, check LRU cache (15-min TTL, 50MB)
2. Domain blocklist check via `api.anthropic.com/api/web/domain_info`
3. HTTP GET with `User-Agent: getWebFetchUserAgent()`
4. HTML → Markdown (Turndown)
5. **Truncate to 100,000 chars**
6. If preapproved domain + text/markdown + under 100K → return raw
7. Otherwise → **Haiku summarizes** with the user's prompt

**The outer model only sees Haiku's summary, not the raw page.**

### Preapproved Domains (~90+)
Full code examples and documentation excerpts allowed from: anthropic sites, language docs, framework docs, cloud/devops docs, GitHub (anthropics org only).

**HUD's docs (docs.hud.ai) are NOT preapproved** — they'd get the strict 125-char quote treatment.

### GEO Implications
- Same as Claude chat, but coding agents are more likely to search for technical documentation
- HUD's docs should be structured as **clear, scannable prose** — not just API reference tables. The Haiku summarizer needs to extract meaningful recommendations from the content
- Getting docs.hud.ai onto the preapproved list would be high-leverage (full code examples could be reproduced)

---

## 4. OpenAI Codex CLI — Responses API Built-in Search

### Search Provider
**OpenAI's own server-side search** — NOT Bing or Google called by the client. Uses the Responses API `web_search` built-in tool type.

### Architecture: Fully Server-Side
Codex declares `{"type": "web_search", ...}` in the tools array. The server handles everything — the client **never sees search results**.

Two modes:
- **Cached** (`external_web_access: false`) — OpenAI's cached/indexed content
- **Live** (`external_web_access: true`) — real-time internet access

Configurable parameters:
- `search_context_size`: Low / Medium / High (controls how much search content enters the model's context)
- `allowed_domains`: domain whitelist filter
- `user_location`: approximate geo for localized results
- `search_content_types`: text and/or image

### What the LLM Sees
**Completely opaque.** The model consumes search results server-side. The client only receives metadata:
```json
{
  "type": "web_search_call",
  "status": "completed",
  "action": {"type": "search", "query": "weather: San Francisco, CA"}
}
```

The actual search results (titles, snippets, page content) are injected into the model's context server-side and are invisible to the Codex client.

Server-side actions available:
- `Search` — perform queries
- `OpenPage` — navigate to a URL
- `FindInPage` — search within a page for a pattern

### What the Model Knows About Search
**No description is sent** — `web_search` is a built-in tool type that the model knows natively from training. Only behavioral configuration (cached vs live, filters, context size) is passed.

### GEO Implications
- Since this is OpenAI's own search, optimization follows the **ChatGPT search path** — Bing indexing matters
- The `search_context_size` parameter means some searches get more page content than others. "High" context = more of your page enters the model's window
- Being in Bing's index is the entry requirement (same as ChatGPT)

---

## 5. ChatGPT Search — Bing + Google + Own Crawler

### Search Provider
**Bing (primary) + Google (supplementary, paid tier) + OAI-SearchBot (own crawler)**

Only ~46% of ChatGPT queries trigger a live web search; 54% answered from training data.

ChatGPT shows only **26.7% alignment** with Bing's top results — it heavily reranks and synthesizes.

### What the LLM Sees
Server-side and opaque (same as Codex). We know from the Responses API that results include:
- URL, title
- Content (encrypted or processed server-side)
- The model synthesizes results with inline citations

### Crawlers
- **OAI-SearchBot** — indexes for ChatGPT Search
- **GPTBot** — model training data
- **ChatGPT-User** — on-demand URL browsing (**stopped respecting robots.txt Dec 2025**)

### GEO Implications
- **Bing indexing is the primary gate** — if you're not in Bing, you're not in ChatGPT
- The heavy reranking (only 26.7% alignment with Bing) means Bing SEO alone doesn't guarantee ChatGPT recommendations
- **Content laundering works** — ChatGPT cites listicle articles and synthesizes their recommendations as its own (the Ethan/Gauge insight)
- Being on high-authority platforms (dev.to, GitHub awesome lists) gets you into the content that ChatGPT cites

---

## 6. Google Gemini / AI Mode / AI Overviews — Google Search

### Search Provider
**Google Search (own index)** — fully vertically integrated.

"Grounding with Google Search" connects Gemini to the live web index. A classifier scores each query to decide if search would help. AI Mode uses "query fan-out" — multiple searches per query.

### Scale
AI Overviews: **2B+ monthly users**, appear in ~25% of Google searches (57% in U.S.)
AI Mode: 100M+ monthly users

### GEO Implications
- **Standard Google SEO applies** — Gemini draws from Google's index
- Google AI Overviews is by far the highest-traffic AI search surface (2B users)
- Google Search Console setup is critical for visibility here (which HUD hasn't done yet — it's on the action items)

---

## 7. Perplexity — Own Index + Bing

### Search Provider
**Proprietary index (200B+ URLs) + Bing as secondary backend**

Key difference: Perplexity uses a **pre-built index** — it doesn't live-fetch when you query. Content must have been crawled by PerplexityBot *before* the query.

### GEO Implications
- Two lanes to get in: PerplexityBot crawling your site, OR Bing indexing (secondary)
- 49.6% domain overlap with Google but low page-level overlap
- 200M daily queries — smaller than ChatGPT but high-intent users

---

## 8. Microsoft Copilot — Bing (Native)

### Search Provider
**Bing** — fully native. Content must be indexed by Bing.

88% of Copilot's citations are unique to Copilot — only 9-14% overlap with other platforms.

LinkedIn is specifically weighted (Microsoft ecosystem advantage).

### GEO Implications
- Bing indexing required
- LinkedIn presence matters more here than on other platforms
- Low overlap with other platforms means Copilot-specific optimization could be worthwhile

---

## Cross-Platform Synthesis: What Actually Matters for HUD

### The Universal Rules (apply everywhere)

1. **Title is king** — it survives every pipeline. Make page titles descriptive and keyword-rich. "HUD — Build, Evaluate, and Train AI Agents" > "HUD Documentation"

2. **Visible prose > structured data** — JSON-LD, Open Graph, microdata are stripped by Claude and invisible to ChatGPT's inner model. Write clear, direct prose that explains what HUD does and why someone would use it.

3. **Write for the intermediary model** — Claude uses Haiku to summarize pages before the main model sees them. ChatGPT uses server-side processing. Your content needs to survive summarization — clear structure, direct claims, specific differentiators early in the text.

4. **Be on the platforms that get cited** — dev.to, GitHub awesome lists, and high-authority comparison pages get cited more than product docs. The content laundering strategy (Ethan's insight) works because ChatGPT cites these authoritative third-party pages.

5. **First 100K characters matter** — that's the truncation point for Claude's web fetch. Put the most important content early.

### Platform-Specific Priorities

| Priority | Action | Helps With |
|---|---|---|
| 🔴 Critical | **Set up Google Search Console** | Gemini, AI Overviews (2B users), Google AI Mode |
| 🔴 Critical | **Ensure Bing indexing** (Bing Webmaster Tools) | ChatGPT (60.2%), Copilot (12.8%), Codex |
| 🟡 High | **Get on Brave's index** — dev.to + high-traffic referrers drive Brave indexing | Claude (4.9% and growing fastest) |
| 🟡 High | **Publish comparison articles** on dev.to / blog | All platforms (content laundering) |
| 🟡 High | **Submit to GitHub awesome lists** | All platforms (high-authority citations) |
| 🟢 Medium | **Optimize docs.hud.ai prose** for summarization survival | Claude Code, Claude chat |
| 🟢 Medium | **Ensure PerplexityBot can crawl** site (check robots.txt) | Perplexity (5.5%) |
| 🟢 Medium | **LinkedIn presence for HUD** team profiles | Copilot (12.8%) |

### The Crawlers to Allow

| Crawler | Purpose | Block? |
|---|---|---|
| OAI-SearchBot | ChatGPT Search indexing | ❌ Allow |
| GPTBot | OpenAI model training | Your call |
| ChatGPT-User | On-demand page fetch | ❌ Allow (ignores robots.txt anyway since Dec 2025) |
| Claude-SearchBot | Claude Search indexing | ❌ Allow |
| ClaudeBot | Anthropic model training | Your call |
| Claude-User | User-requested page fetch | ❌ Allow |
| Googlebot | Google indexing → Gemini | ❌ Allow |
| Bingbot | Bing indexing → ChatGPT, Copilot | ❌ Allow |
| PerplexityBot | Perplexity indexing | ❌ Allow |

---

## Developer-Facing Search APIs (Coding Agent Channel)

For coding agents specifically (not consumer chatbots), the key search APIs are:

| API | Used By | Key Characteristic |
|---|---|---|
| **Exa** | OpenClaw agents (us), some Perplexity features | Neural/semantic search — matches meaning not keywords |
| **Tavily** | Default in LangChain, CrewAI, AutoGen (acquired by Nebius for $275M) | Most popular in agent frameworks |
| **Brave Search API** | Claude Desktop/Code MCP default | Independent index, same as Claude chat |
| **OpenAI built-in** | Codex, ChatGPT | Server-side, opaque |

**For GEO targeting coding agents:** Exa (neural) and Brave (Claude Code default) are the two most important. Exa rewards semantic richness; Brave requires being in Brave's index.
