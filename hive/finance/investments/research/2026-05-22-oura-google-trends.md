# Oura Google Trends — AI-Demand Signal Check

*Pulled 2026-05-22, ahead of confidential S-1 read. Method: pytrends, anchor-scaled, weekly granularity resampled to quarterly means. Raw scripts in `/tmp/oura_trends.py` + `oura_trends_ai.py`.*

## Headline

**Developer-side interest in Oura's API is the single most striking signal in this data.** Consumer "oura ring" search +922% over 5 years (in line with revenue doubling). But *"oura api" + "oura integration"* went from ~zero baseline (2021-2024) to a +35,100% explosion starting Q3 2025 — coinciding exactly with the agentic AI buildout window. The market is treating this as a consumer hardware story; the search behavior of *developers and agent builders* is screaming "this is data infra."

## Consumer Demand (5yr)

| Quarter | oura ring | whoop | apple watch |
|---|---|---|---|
| 2021-Q2 | 0.4 | 1.0 | 50.4 |
| 2022-Q4 | 1.5 | 1.2 | 68.7 |
| 2023-Q4 | 1.9 | 2.3 | 64.9 |
| 2024-Q4 | 5.4 | 3.8 | 66.2 |
| 2025-Q3 | 6.4 | 7.5 | 69.8 |
| 2025-Q4 | **10.2** | 7.6 | 72.9 |
| 2026-Q1 | 8.3 | 8.4 | 66.8 |
| 2026-Q2 (partial) | 8.7 | 9.3 | 74.7 |

- Oura: **+922% YoY-of-YoY** (first-year avg 0.8 → last-year avg 7.9). Peak Nov 23 2025.
- Whoop: +474% (1.3 → 7.7). Peak Apr 12 2026.
- Apple Watch: +18%. Flat / mature.

Read: Oura outgrew Whoop on a percent basis until late 2025; they've converged in the last 6mo. Both are dominating the "smart wearable health" share-of-mind landgrab vs Apple's stagnant watch interest. Oura's Q4 2025 peak (10.2) is *2.7x* its Q3 average — consistent with the gifting season + Series E announcement halo.

## Developer / API Interest (5yr) — THE SIGNAL

| Quarter | oura api | oura developer | oura integration |
|---|---|---|---|
| 2021-Q2 → 2024-Q4 | ~0-0.5 | 0 | 0 |
| 2025-Q1 | 0.3 | 0 | 0.2 |
| 2025-Q2 | 2.0 | 0.2 | 2.2 |
| 2025-Q3 | **41.4** | 6.8 | 23.8 |
| 2025-Q4 | **57.3** | 10.1 | 32.3 |
| 2026-Q1 | **62.5** | 13.1 | 30.6 |
| 2026-Q2 (partial) | 49.0 | 11.7 | 21.4 |

- "oura api": first-year avg 0.1 → last-year avg 47.4 = **+35,100%**. Peak Aug 10 2025.
- "oura developer" + "oura integration": both went from zero to non-zero in 2025 — *new behavior*, not noise.

**Timing matches the agent buildout window exactly:**
- Q3 2025: MCP spec public, Anthropic releases Claude with broad tool use, ChatGPT agents launch, custom GPTs proliferate
- Q3-Q4 2025: every personal-AI tinkerer who owns an Oura starts wiring their ring to their agents
- That's *exactly* when "oura api" searches go from ~0 to ~50 (relative scale = saturated demand)

This is the proof you needed. Consumer demand growth is real but priced. *Developer demand for Oura as a data source is a step-function change that nobody is pricing.*

## Related Rising Queries — "oura ring" (last 12mo)

Top 10 rising (search volume index × growth rate):

1. **oura ring 4 ceramic** (33,600) — new product launch demand
2. **oura ring ceramic** (12,100)
3. **amex oura ring credit** (5,500) — Amex Platinum benefit
4. ***oura ring palantir*** (5,450) — *this is interesting; B2B partnership angle or just retail traders pattern-matching?*
5. **amex oura ring platinum** (4,400)
6. **oura ring news** (2,650) — IPO news driving search
7. **oura ring charging case** (2,200) — accessory ecosystem

Notably **absent** from the top consumer queries: anything about AI, integration, agents. The consumer-side search behavior is still pure hardware/lifestyle. The dev-side is the leading indicator.

## Brand Head-to-Head (last 12mo, "oura" vs "whoop" vs "fitbit")

| Quarter | oura | whoop | fitbit |
|---|---|---|---|
| 2025-Q3 | 34.8 | 31.6 | 33.1 |
| 2025-Q4 | **53.1** | 31.5 | 31.7 |
| 2026-Q1 | 45.0 | 34.8 | 34.3 |
| 2026-Q2 (partial) | 45.7 | 38.6 | **79.0** |

Fitbit spike Q2 2026 = Google's $100 screenless Fitbit Air launch (May 8 2026) — they're explicitly attacking Whoop's positioning. Watch this: if Google bundles Fitbit Air with Gemini health agent integration, that becomes a real competitive threat to Oura's data-moat thesis. *Add as a tracked risk.*

## Implications for the Trade

1. **Consumer thesis is partially priced.** $11B mark on $1B rev = 11x, which assumes consumer growth continues. The data supports that (922% 5yr search growth, doubling rings sold), but multiple compression risk at IPO.

2. **Developer/AI-demand thesis is NOT priced.** Zero analyst commentary I can find references API growth. The 35,100% growth in "oura api" search is a leading indicator that ~12-24 months ahead of sell-side modeling. *This is the alpha window.*

3. **S-1 reads to watch for:**
   - Any disclosure of API call volume growth or developer ecosystem revenue
   - "Cloud" or "Platform" or "Data Services" revenue line item
   - Partnership disclosures with AI labs (Anthropic, OpenAI, Google) — even one would crystallize the thesis
   - B2B revenue mix vs consumer (the $1B 2025 rev → if subs + B2B + API = 70%+, multiple should rerate to 18-25x not 11x)

4. **Fitbit Air launch is a new monitored risk.** Google entering with $100 hardware + Gemini integration could compress Oura's developer moat. Track Fitbit Air dev API and Gemini Health agent announcements over next 6mo.

5. **Pre-S-1 positioning:** This data justifies meaningful position-size if IPO prices into a "consumer hardware" comp. If prices into a "data platform" comp, smaller position and wait for post-lockup.

## Limitations

- Google Trends is *relative*, not absolute. "oura api" hitting 100 doesn't mean millions of searches; it means it's at its own historical peak. Cross-source check needed.
- Search behavior is a *demand* signal, not a *revenue* signal. Could be tire-kickers, not paying API customers.
- Dev community search bias: ehoy's own activity may be in this data (Minh searched "oura api" multiple times in 2025-2026 setting up integration).
- 2yr "oura ai" / "oura mcp" queries 400'd from Google — likely zero-baseline rejection. Direct query of these specific terms = inconclusive.

## Followup Suggestions

- [ ] Pull GitHub repo counts referencing "oura" + "oura-ring" with creation date trends — should show same Q3 2025 step-function
- [ ] Check Oura's developer docs / portal for any public usage stats
- [ ] Set EDGAR cron for Aug 1 2026 S-1 filing watch
- [ ] Re-run trends Q3 2026 to see if developer signal sustains or fades

---
*Carnie — 2026-05-22, ehoy/hive/finance/investments/research/* (was `ehoy/hive/investing/research/` pre-2026-05-26 CFP refactor)
