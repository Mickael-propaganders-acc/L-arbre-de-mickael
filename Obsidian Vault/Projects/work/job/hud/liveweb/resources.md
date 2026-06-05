# LiveWeb — Data Sources & Resources

## Exploration Log

### 2026-01-13: Reddit Limitation Discovered

**Context:** Dylan had previously explored and rejected Reddit — but this wasn't communicated until after a day of Reddit exploration. Coordination gap worth noting for future work.

**Problem:** LLMs can reverse-search to find the original Reddit thread. For image-based posts, this is a hard blocker (reverse image search). For text-based posts, we explored mitigations.

**Text obfuscation attempts:**
- Paraphrasing — Tested on TOMT perfume post. ChatGPT still found it.
- Translation round-trips (JP/ID/TR/RU → EN) — Preserved too much semantic signal. Core features survived all hops.
- Feature lottery (drop 2 of 6 features) — Promising but untested at scale.
- Register shift (insurance appraiser voice, eBay listing) — Promising but manual.

**Core insight:** The "threat" is that task text can be Googled to find the source. But TOMT-style posts are naturally hard to match because everyone describes the same thing differently ("movie where kid gets lost" vs "90s film, boy separated from parents, shopping center"). The defense might be intrinsic to the domain.

**Counter-insight:** If the fingerprint is rare enough (e.g., "tattoo swallows white bottle perfume"), semantic uniqueness defeats obfuscation. The conjunction is findable even without exact terms.

**Decision:** Pivot to exploring non-indexed sources where reverse-search is structurally impossible.

---

### 2026-01-13: Non-Indexed Source Exploration

**Discord:**
- Explored fragrance, mechanical keyboard, book, antique servers
- **Problem:** Discord culture is conversational, not request→solve→close. No "Solved" flair workflow. Hard to extract clean task/answer pairs.
- **Finding:** Servers like MechKeys (46K), Scented Waters (10K), Clock TV have help channels but lack the structured Q&A pattern.
- **Verdict:** Better as verification layer than primary source.

**Login-walled forums (promising):**
| Forum | Category | Size | Notes |
|-------|----------|------|-------|
| Ravelry | Yarn/knitting | 9M+ | Text-heavy, active ID culture, login-walled |
| WatchUSeek | Watches | 500K+ | Authentication, serial lookups |
| Head-Fi | Audio | 900K+ | Equipment ID from specs + sound signature |
| The Fedora Lounge | Vintage clothing | ? | Tag/construction/era ID |
| Practical Machinist | Industrial equipment | ? | Nameplate/casting ID |
| Bladeforums | Knives | 250K+ | Maker ID, authentication |
| Geekhack/Deskthority | Keyboards | ? | Vintage keyboard ID |

**Dead internet archives (most promising):**
- Original source doesn't exist → reverse-search impossible by construction
- Yahoo Answers (died May 2021) — massive, product Q&A exists
- Amazon Q&A historical data — academic scrapes may exist
- Forum graveyards (Archive Team releases, phpBB dumps)
- Usenet/mailing list archives

**Deep research queries prepared:**
1. Login-walled hobbyist forums with product ID culture
2. Dead internet archives with consumer product Q&A data

---

## Reddit Sources (Deprioritized)

**Status:** On hold pending resolution of reverse-search problem. May revisit if obfuscation techniques prove viable at scale.

Rate limit: 100 req/min (free tier) = ~10K posts/day feasible

### "Identification" Subreddit Ecosystem

These communities share a common pattern: users post items/media they can't identify, community provides answers, posts get marked "Solved" or "Found". **Key property: adversarial to pretraining** — exact match requirement means training data doesn't help, might hurt (pattern-match to wrong similar thing).

#### Tier 1: High Volume, Text-Heavy, Clean Ground Truth

| Subreddit | Members | Focus | Notes |
|-----------|---------|-------|-------|
| r/tipofmytongue | 2.5M | Songs, movies, books, games, TV, artwork | 48% solve rate within 48h. Founded 2009. |
| r/whatisthisthing | ~3M | General objects, tools, gadgets | Featured on Jimmy Kimmel. **Bans AI answers explicitly**. Hit-and-run case led to arrest via car part ID. |
| r/HelpMeFind | 2.3M | General finding requests | "Found!" flair |

#### Tier 2: Domain-Specific Identification

**Nature/Science:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/whatsthisplant | 202K | Plant identification |
| r/whatsthisbug | 180K | Insects, spiders, arthropods. BugGuide.net documents common mistakes from this sub. |
| r/whatsthisbird | ? | Bird identification |
| r/whatsthisrock | ? | Rocks, minerals, geology |
| r/fossilid | ? | Fossil identification |
| r/mycology | ? | Mushroom/fungi ID (bans psychedelic ingestion posts) |

**Objects/Products:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/whatisthiscar | ? | Vehicle identification. Bans AI-generated images. |
| r/identifythisfont | ? | Typography, font identification |
| r/whatisthiscookiecutter | 440K+ | Cookie cutter shapes. NYT feature (Dec 2023). |
| r/whatisthisyarn | ? | Yarn identification for crafters |
| r/whatisthisfish | ? | Fish identification |
| r/whatisthisworth | ? | Art/antique valuation |

**Media/Entertainment:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/tipofmyjoystick | 419K | Video game identification from screenshots/descriptions |

**Locations:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/WhereIsThis | ~100K | Location ID from photos. Related: r/GeoGuessr, r/PictureGame |

**Art/Antiques:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/WhatIsThisPainting | ? | Art/artist identification, signature decoding |
| r/Antiques | ? | General antiques, valuation |

#### Tier 3: Authentication/Legit Check Communities

These test a different skill: distinguishing real from fake. Notable: error rates are high even among humans.

**Sneakers:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/Sneakers | ? | Main community, no transactions |
| r/SneakerMarket | ? | Trading, partnered with LegitApp. Strict LC requirements. |
| r/Repsneakers | 70K+ | Replica sneakers. Heavy QC/LC culture. |
| r/LegitCheck, r/LegitChecker | ? | Dedicated authentication |

**Watches:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/watches | ? | Main community. **Notable: 75% error rate in one auth experiment** (genuine Omega called fake) |
| r/WatchExchange | ? | Trading. WatchCharts RepCheck tool for seller reputation. |
| r/RepTime | 170K+ | Replica watches |
| r/LegitCheckWatches | ? | Dedicated authentication |

**Coins:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/coins | 36K+ (2019) | Coin ID and grading. Also: Numista forums. |

**E-Commerce:**
| Subreddit | Members | Focus |
|-----------|---------|-------|
| r/BuyItForLife | 3.4M | Durable product recommendations. "Request" flair. |
| r/findfashion | ~900K | Fashion item identification. "Found" flair. |

---

## Community Quality Indicators

- **Flair systems**: [TOMT][Song], "Solved" tags, etc.
- **Moderator verification**: r/AskDocs verifies health professionals
- **Solve rate tracking**: r/tipofmytongue tracks 48% within 48h
- **Response time**: Median ~3 hours for many communities
- **AI policies emerging**: r/whatisthisthing requires proof, r/whatisthiscar bans AI images

---

## Real-World Impact Cases

These demonstrate the stakes and verification quality:

1. **Fatal hit-and-run arrest (2018)**: Reddit sleuth ID'd car part as 1988 Chevy Silverado headlamp bezel → arrest
2. **Child trafficking investigations**: r/TraceAnObject (Europe/Australia) used for victim identification
3. **Medical procedure spread**: r/noburp community (31K) led to Botox procedure adoption (1,800+ treated since 2019)
4. **Carbon monoxide incident (2015)**: Famous case where Reddit saved user's life

---

## Non-Reddit Sources

### Login-Walled Forums (To Explore)

**Audio/Tech:**
- **Head-Fi** — 900K+ members. Headphone/DAC/amp recommendations and identification.
- **Geekhack** — Mechanical keyboards. IC and ID threads.
- **Deskthority** — European mech keyboard wiki + forum. Vintage keyboard identification.

**Watches:**
- **WatchUSeek** — 500K+ members. Authentication, identification, serial number lookups.
- **Omega Forums** — Brand-specific, deep expertise.
- **Rolex Forums** — Authentication is huge here.

**Collectibles:**
- **Bladeforums** — Knives. 250K+ members. Authentication, maker ID.
- **The Fedora Lounge** — Vintage clothing, especially menswear. "ID this jacket" threads.
- **Vintage Guitar Forum (VGF)** — Guitar authentication, serial lookups.

**Crafts:**
- **Ravelry** — Knitting/crochet. Yarn and pattern identification. 9M+ members, login-walled.
- **Practical Machinist** — Machine tools. "What lathe is this?" threads constantly.

### Dead Internet Archives (To Explore)

**Defunct Q&A:**
- **Yahoo Answers** — Shut down May 2021. Academic dumps exist.
- **Askville** (Amazon's Q&A) — Shut down 2013.
- **Amazon product Q&A** — Historical scrapes may exist in academic datasets.

**Forum Archives:**
- **Archive Team releases** — Save forums before shutdown
- **Usenet archives** — Google Groups partial, independent archives
- **phpBB/vBulletin forum dumps** — Scattered across data hoarding communities

### Authentication Services (for ground truth verification)
- **CheckCheck** — Sneakers, luxury items. Dual-expert review.
- **LegitApp** — 3M+ authentications. 50+ experts.
- **Coinoscope** — AI coin identification app

---

## API Access

- **Official (PRAW)**: Free, 100 req/min, supports flair filter, time filter, keyword search
- **Arctic Shift**: Free, historical data, bulk downloads — https://arctic-shift.photon-reddit.com/
- **GDPR Export**: Requested 2026-01-12, 3-7 day wait (~2026-01-17)

---

## Task Mining Strategy

### Current Direction: Non-Indexed Sources

The goal is finding sources where reverse-search is structurally impossible:
1. **Login-walled forums** — Content not indexed by search engines
2. **Dead internet archives** — Original source doesn't exist anymore
3. **Procedural tasks** — Navigation IS the test, not finding text

### Obfuscation Techniques (If Using Indexed Sources)

If we return to Reddit:
- **Use answer as ground truth, generate task from scratch** — Reddit thread = answer key, task prompt = synthetic
- **Multi-hop tasks** — Finding the thread is step 1 of 3
- **Feature lottery** — Randomly drop features, test if still solvable
- **Natural paraphrasing** — The TOMT problem is that everyone describes differently anyway

### Key Insight: Adversarial to Pretraining
The exact-match requirement means:
- Training data doesn't help
- Might hurt (pattern-match to similar but wrong thing)
- Tests retrieval + navigation, not memorization

---

## Next Steps

1. [x] ~~PRAW script to count posts by subreddit/flair/year~~ (deprioritized)
2. [ ] Run deep research: Login-walled forums with product ID culture
3. [ ] Run deep research: Dead internet archives with consumer product Q&A
4. [ ] Evaluate results, pick 2-3 sources to prototype
5. [ ] Check GDPR export (~2026-01-17)
6. [ ] Define task extraction pipeline for chosen sources
