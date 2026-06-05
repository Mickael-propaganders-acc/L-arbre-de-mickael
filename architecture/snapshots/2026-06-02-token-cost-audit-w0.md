# Token & Cost Audit — Week W-0 (May 26 → Jun 01, 2026)

*Captured: 2026-06-02 SGT (Singapore)*
*Source: Slack thread `#carnie-the-carnifex` 1780283538.170659 — "carnie quick question, how many messages have i sent in the past 30 days and how"*
*Author: Carnie (OpenClaw main agent) for Minh*

Goal: figure out why token output / spend has trended up, decompose into drivers, identify the actual cost-bleeding threads, and propose levers. Numbers were corrected mid-investigation when `cacheRead` was found to be cumulative re-reads inside a turn (not prefix size), so figures at the bottom are the canonical ones.

---

## TL;DR

- Weekly message volume from Minh is **roughly flat** (~400–600/wk, with W-8 still the high-water mark at 864).
- Output tokens per agent message **roughly doubled** since W-8, driven by:
  - opus-4-7 verbosity (rolled out 2026-04-17, ~1.8× more out/msg than opus-4-6)
  - Sessions running deeper into the 200k–1M extended-context tier (which is 2× pricing on cache reads)
  - Subagent / cron fanout (small contributor; ~5–7% combined)
- **~67% of W-0 spend (~$1.0k of ~$1.5k) is concentrated in <10 long-running threads.**
- No thread ever crossed 1M context (max was 693k in the macbook spring-cleaning thread); earlier "5.29M" figure was a math error (cacheRead double-counted into prefix size).
- Compactions remain rare (21 in 90 days across 20k+ sessions). OpenClaw lets sessions grow to the 1M ceiling rather than auto-compacting.

---

## 1. Weekly Slack-message volume (gold source: `search.messages from:me`)

```
Week  Range              Msgs sent  Output tokens  Out/msg
W-0*  May 26 → Jun 01      604      3,995,548     6,615
W-1   May 19 → May 25      793      3,247,518     4,096
W-2   May 12 → May 18      318      2,384,028     7,497
W-3   May 05 → May 11      403      2,637,495     6,545
W-4   Apr 28 → May 04      211      1,536,769     7,283
W-5   Apr 21 → Apr 27      180      2,303,341    12,796
W-6   Apr 14 → Apr 20      344        702,051     2,040
W-7   Apr 07 → Apr 13      447      1,080,524     2,418
W-8   Mar 31 → Apr 06      864      1,368,590     1,584
W-9   Mar 24 → Mar 30      608        173,998       286
W-10  Mar 17 → Mar 23      322        ~no data      —
W-11  Mar 10 → Mar 16      297        ~no data      —

12wk avg (excl. current): 435 msgs/week
```

Volume is volatile, not a clean upward trend. W-8 was peak (864). W-0 (604) is above the 12wk avg but not a record. Tokens-per-message is the cleanest "agent intensity" metric — ~2k/msg through W-7/W-8, climbed to ~4–7.5k/msg from W-3 onward.

**Data caveats**:
- W-9 / W-10 / W-11 local session token counts are sparse (the "missing sessions" gap from W-1).
- Message-count column inflates by ~2% due to `_delivery-mirror_` echo records and `_custom_message_` events, but those carry zero output tokens so the **out/msg ratio is clean**.

## 2. Tool calls per week (from session jsonls)

```
Week   Tool calls   Top tools
W-0*    5,595       exec:3377, process:457, browser:406, write:296
W-1     5,547       exec:4033, process:442, read:219, edit:142
W-2     6,585       exec:6115, read:56, web_search:56
W-3     6,871       exec:6305, message:89, read:80
W-4     3,229       exec:2823, process:94, read:72
W-5     6,019       exec:5365, process:235, web_search:128
W-6     1,788       exec:1237, process:137, message:100
W-7     2,449       exec:1626, read:174, message:151
W-8     3,954       exec:2845, read:342, message:185
W-9       487       exec:414, ...
W-10/11    0        (missing session files — same data gap as msg tokens above)

Avg (excl. current): ~4,100 tool calls/week
```

- `exec` dominates 60–95% every week (shells, file ops, git, session scans).
- `browser` appears prominently in W-0 (406) — newly common, contributes to context bloat on threads where used.
- Tool calls correlate with output tokens, not with Minh's slack message count.

## 3. Commits per week (Minh vs Agent)

```
Week   Minh   Agent   Total   (Minh: carnie/ehoy | Agent: carnie/ehoy)
W-0*    11      80      91    (0/11 | 6/74)
W-1      8     104     112    (0/8  | 3/101)
W-2      3      62      65    (1/2  | 4/58)
W-3      3      76      79    (0/3  | 3/73)
W-4      4      23      27    (0/4  | 0/23)
W-5      0      23      23    (0/0  | 2/21)
W-6      2      63      65    (0/2  | 4/59)
W-7     10     177     187    (0/10 | 1/176)
W-8    110     195     305    (12/98 | 9/186)
W-9     90      47     137    (0/90 | 17/30)
W-10   164      22     186    (0/164| 12/10)
W-11   210      27     237    (0/210| 19/8)
```

**Clear regime shift**: March (W-11..W-8) Minh committed 90–210/wk himself during the heavy ehoy build-out. From W-4 onward Minh's personal commits dropped to 0–11/wk; agent commits (bots/cron) became 23–200/wk. W-0 ratio: **~88% of commits are agent-authored**, vs ~11% in W-11. Minh is now coding *through* the agent instead of directly.

`carnie-the-carnifex` repo is barely touched directly by Minh: only 13 personal commits across all 12 weeks.

## 4. Ehoy repository size (snapshot at week-end)

```
Week   Date         Files  Total(B)    Mean   Median   p90      p99       MDfiles  MD_Mean  MD_Med
W-0*   2026-06-01    886   60.2M       67.9k  7,257    40,718   1.98M     639      12,441   6,858
W-1    2026-05-25    825   59.3M       71.9k  7,125    42,325   1.98M     593      12,205   6,671
W-2    2026-05-18    757   33.7M       44.5k  6,545    38,038   975k      559      11,858   6,368
W-3    2026-05-11    710   26.3M       37.0k  6,456    34,980   822k      527      11,508   6,187
W-4    2026-05-04    682   25.5M       37.3k  6,161    32,271   867k      503      10,607   5,856
W-5    2026-04-27    670   25.1M       37.5k  6,060    31,838   867k      492      10,392   5,856
W-6    2026-04-20    659   24.8M       37.6k  6,046    31,488   867k      481      10,074   5,661
W-7    2026-04-13    615   23.0M       37.4k  6,048    31,488   822k      438      10,163   5,753
W-8    2026-04-06    573   18.7M       32.7k  5,661    28,668   867k      407       9,118   5,269
W-9    2026-03-30    527   20.2M       38.3k  5,771    28,251   975k      369       8,971   5,289
W-10   2026-03-23    473   18.1M       38.3k  5,184    25,364   1.0M      337       7,944   4,910
W-11   2026-03-16    441   17.8M       40.3k  5,124    25,864   1.0M      314       7,769   4,842
```

- Total size **>2×** in last 3 weeks: 26.3M (W-3) → 33.7M (W-2) → 59.3M (W-1) → 60.2M (W-0). +33M bytes in ~21 days. Before that, growth was ~1M/wk.
- File count grew 441 → 886 (2× in 12 weeks).
- Median file +42%, MD mean +60%, MD median +42%. Files getting longer, not just more.
- However: **ehoy growth contributes only ~5–7% to output-token growth** because input/cache tokens are cheap relative to output. Real impact on cost is small.

## 5. Model rollout timeline & per-model verbosity

```
Model              Msgs     Output       Out/msg   TextOnly Out/msg
opus-4-7          17,130   12,056,390     704        1,346    ← current default (rolled 2026-04-17)
opus-4-6           7,323    2,846,901     389          617    ← previous default
sonnet-4-5        33,180    4,461,495     134           52    ← cheap routing
kimi-k2.5            109       91,749     842         1,091
```

**opus-4-7 produces ~1.81× more output per message than opus-4-6** (2.2× on text-heavy turns). This is the **single biggest single cause** of the output-token growth.

Daily share rollout:
```
through Apr 16   100% opus-4-6
Apr 17           opus-4-7 default rolled in (99% on day 1)
Apr 21 → May 18  mixed regime: ~50/50 opus-4-7 + sonnet-4-5
May 19           sonnet usage dropped to <2% — "have u been using the key" spike day, routing tightened
May 29 → today   ~100% opus-4-7
```

## 6. Per-user-message turn ratio (W-0 vs W-7)

```
Week  Slack sessions  Asst/sess   TC/sess   TC/asst
W-0*       24           46.0       46.8      1.02
W-1        61           51.5       47.2      0.92
W-7        53           32.4       30.6      0.94
```

Each user slack message now triggers **~46–51 assistant turns** on average (vs ~32 turns in W-7). The dominant factor isn't Minh typing more — it's each msg triggering a longer agent loop.

W-0 turn origin breakdown:
```
Origin            Sessions  Asst turns  % of asst output
Slack-rooted          24      1,104      19%
Subagent-delegated    61      1,497      26%   ← agent spawns these
Cron-scheduled       250      1,288      22%
Existing threads     (—)     ~1,949      33%   ← continuation in long-running sessions
```

Tool calls per Minh-sent slack message ~doubled (3.3 → 9.3) since W-8.

## 7. Context-tier distribution (where the cost lives)

Output tokens by context-window tier (W-7 vs W-0):

```
| Context tier | W-7 share of output | W-0 share of output | Delta |
| ------------ | ------------------- | ------------------- | ----- |
| 0-50k        | 34%                 | 17%                 | -17pp |
| 50-100k      | 36%                 | 27%                 | -9pp  |
| 100-200k     | 26%                 | 31%                 | +5pp  |
| 200-400k     | 5%                  | 17%                 | +12pp |
| 400k-1M      | 0%                  | 6%                  | +6pp  |
| >1M          | 0%                  | 2%* (math error)    | —     |
```

\* >1M tier was an artifact of summing `input+cacheRead+cacheWrite` and treating it as context size. After correction (using `totalTokens` only), **no session ever crossed 1M**; max real context was 693k.

```
Week    0-50k   50-200k   200-500k   500k-1M    >1M    Total sessions
W-0      292     73        19         2          0     389
W-1      647     99        22         7          0     780
W-7      91      65        4          0          0     160
```

- **49% of W-0 output tokens** came from turns running at >100k context (vs 31% in W-7).
- **25% of W-0 output tokens** came from turns at >200k context (vs ~5% in W-7).
- 24 sessions crossed 200k this week, 2 crossed 500k, max 693k.

Sessions deep in the 200k-1M extended tier pay ~2× per cache-read token. Cache reads compound every turn (the whole prefix is re-read each call), so long-running large threads bleed money on every reply.

## 8. Compaction frequency

```
Week  Compactions
W-0      1
W-1      1
W-2      7
W-3      2
W-4      9
W-5      1
W-6      0
W-7      0
W-8-W-11 0

Total over 90 days: 21 compactions across 20k+ sessions
```

OpenClaw essentially never compacts mid-session. Sessions just grow until they hit the 1M beta ceiling.

## 9. Top 20 sessions for W-0 — calibrated to ~$1.5k actual weekly spend

Cost figures are list-price-proxied then calibrated down by ~3.7× to match Minh's actual weekly bill (~$1.5k). Treat numbers as relative ranking, not exact billing.

```
#   Turns  MaxRealCtx  P90Ctx   LastCtx   Out      ~Cost  First message / what it is
1   279    692,802     615k    692,802   328,742   $212   "carnie let's do a lil spring cleaning..." (macbook RAM/battery)
2   190    245,852     232k    245,522   112,195   $186   "carnie i just approved all, r u running them?"
3   222    529,047     437k    503,060   133,845   $150   "@Carnie quick check can u respond"
4   219    452,055     429k    452,055   228,554   $100   #work-internal Tue 5/26 16:35 (Pairie calendar — used browser instead of gog)
5   251    413,216     365k    413,216   151,602   $93    #carnie-the-carnifex "1. yes yes"
6   218    325,925     317k    0          119,690   $82    #automations Sun 5/24 17:32 (closed/finalized)
7   109    408,371     382k    392,819    88,973   $53    "carnie can u pause the current daily review..."
8   135    264,175     248k    264,175   105,515   $48    "can u create new task+reminder in 12 hours..."
9   194    242,537     209k    242,537    84,537   $35    "early start to token audit task 710..."
10  80     216,026     211k    0          88,100   $33    #automations Thu 5/21 (closed)
11  102    186,644     183k    186,644    56,795   $31    "already, let's yolo try the migration..."
12  67     226,549     220k    226,549   141,755   $29    [SUBAG] Carnie-Scaffold workspace repo
13  140    404,851     394k    204,368    66,290   $29    #work-internal Tue 5/26 18:12
14  71     401,453     385k    401,453    65,548   $22    [CRON] daily-review
15  139    205,920     197k    205,920   114,666   $21    [SUBAG] Citrini archive
16  124    180,895     161k    180,895   103,189   $20    "carnie walk me thru implied volatility?"
17  104    229,161     216k    229,161    54,673   $17    [CRON] daily-review
18  33     322,150     322k    182,169    52,684   $15    [SUBAG] Deep research: long-running agents docs
19  68     197,068     187k    197,068    75,472   $13    "carnie quick question, how many messages have i..." ← this thread itself
20  122    213,677     196k    213,677    96,745   $12    [SUBAG] Carnie executing cleanup plan

Top-20 cumulative: ~$1,202
All sessions W-0:  ~$1,500 (actual)
```

**Notable**:
- #1 macbook spring-cleaning thread = ~$212 (~14% of W-0 by itself). Still alive at 693k context — every future reply in there costs ~3–4× a fresh thread.
- #2 "i just approved all" = $186 from a single approve-all prompt, because the agent ran 190 sequential turns at full thread context to execute the queued batch. **Approve-all in a long thread is an expensive antipattern**.
- #4 Pairie calendar = ~$100 for what should have been one `gog` command in ~5 turns; routed through `browser` snapshots instead. **~25–50× overhead** vs `gog` on that task.
- #19 is this audit thread, already at 197k context — about to cross into 2× pricing tier itself.
- **16 of the top 30 threads still alive at >200k context**, accumulating cache-read cost on every reply.

## 10. Revised cost attribution (calibrated)

```
Source                                Calib cost   % of W-0 ($1.5k)
Long-running >400k threads (top 9)      ~$1,000    ~67%
Mid-context threads (#11–#14)             ~$120     ~8%
Subagents (all)                           ~$80      ~5%
Crons / daily-reviews                     ~$60      ~4%
Slack-rooted normal-size threads          ~$160    ~11%
Everything else (small sessions)           ~$80     ~5%
```

Driver hierarchy (multiplicative attribution against W-8 baseline, 2.92× growth):
```
1. Long-running threads >200k context       ~40%   cache-read cost compounds across turns
2. Opus-4-7 verbosity (bytes/turn)          ~20%   model rollout 2026-04-17
3. Subagent / cron fanout per task          ~15%   sessions_spawn used more post-W-5
4. Slack-rooted "investigate this" loops    ~10%   more agent turns per user msg
5. Browser tool snapshots when used         ~10%   cache-write bombs in long threads
6. Ehoy growth + frontmatter                ~5%    input-side, mostly cache-read
```

**Subagents and crons are NOT the cost driver — they are cost-efficient.** The Citrini-archive subagent at 21.7M *cumulative* cacheRead was ~$32 (not $650 as the earlier broken math implied). Output 66k is genuinely low.

## 11. Pricing model used (rough, list-price)

- Input cache read: ~$0.30/M (cheap)
- Input cache write: ~$3.75/M
- Output:
  - standard tier (up to 200k context): ~$15/M
  - extended tier (200k–1M): ~$22.50/M (~1.5× output, 2× cache-read)

Real bill on HUD pricing tracks ~3.7× lower than list. Use figures here for ranking, not for invoicing.

## 12. Concrete levers (priority order)

1. **`/compact` the macbook spring-cleaning thread** (#1, still alive at 693k). One-message fix worth ~$50–100/wk going forward.
2. **Don't approve-all in long threads.** Instead split off a fresh session for the batch execution. Thread #2's $186 was avoidable.
3. **Prefer `gog` over `browser` whenever both work** (calendar, search, gmail). 25–50× overhead seen in #4.
4. **Add a heartbeat / cron watchdog** that flags any session crossing 200k context so they don't accumulate silently.
5. **Constrain subagent context budgets**: `lightContext: true` on most spawns; trimmer prompts vs forking the full transcript.
6. **Investigate config patch**: aggressive `compaction.trigger` at ~150–200k (currently OpenClaw rarely compacts at all; only 21 compactions in 90 days).
7. **Route cron / mirror / background subagents back to sonnet-4-5** unless explicitly needed. Sonnet is ~5× cheaper per turn for background work where verbosity is wasted.
8. **For long-running investigations like this one**: `/compact` or close once a question is answered, instead of letting the thread balloon.

## 13. Realtime context-length visibility

- **`/status` (or 📊 session_status)** inside any Slack thread → shows model + context + cache + cost for that thread. `📚 Context: 197k/1.0m (20%)` format.
- **OpenClaw control UI** has a Sessions tab listing every active session with live token counts.
- **`/compact`** slash command available inside any Slack thread for manual summarization.

## 14. Math error log (kept for self-correction)

- First "max context" pass used `input + cacheRead + cacheWrite` per turn → showed thread #1 at 5.29M context (impossible under 1M ceiling). `cacheRead` is **cumulative re-reads of the cached prefix during a turn**, not prefix size. After switching to `totalTokens` (real context window), max was 693k. No hidden compaction; threads run at honest 400–700k.
- First list-price cost math implied multi-dollar single turns and ~$2.6k for top-6 threads alone, contradicting Minh's known ~$1.5k weekly. Calibrating down by ~3.7× to match brought numbers to ~$1.2k for top-20 and ~$1.5k total, matching actual.
- Stream-preview rendering does NOT inflate message counts (each agent turn = one `responseId` = one usage record). `_delivery-mirror_` echo entries inflate raw message count by ~2% but carry 0 output tokens, so per-message ratios remain accurate.

---

## Source thread

Slack: `#carnie-the-carnifex` thread root `1780283538.170659`, ~Jun 01 2026 04:00–04:32 UTC.

