# Warhammer Army Pricing Task - Prompt Design Heuristics

## Problem: Temporal Ambiguity
Prompts like "Find a recent competitive list from late 2025 or early 2026" are problematic because:
- "Recent" changes meaning over time
- Multiple valid lists could match the criteria
- Ground truth becomes ambiguous
- Evaluator can't definitively say if AI found the "correct" list

## Current Prompts That Need Fixing

### Too Vague (multiple valid interpretations)
- "Find a competitive Tyranids list from late 2025 or early January 2026"
- "Find a competitive Adeptus Custodes list from January 2026 GTs"
- "Find the best recent GSC tournament result"

### Better (but still imperfect)
- "T'au Empire won the Palm Springs Supermajor in January 2026" - specific event
- "Necrons Starshatter Arsenal won the IV Iberian Ham GT in Spain in January 2026" - specific event + detachment
- "Chaos Daemons Scintillating Legion with triple Lords of Change won the Akron Brew Brawl GT in January 2026" - specific event + archetype

## Heuristics for Unambiguous Prompts

### 1. Specify the EXACT tournament
- Name the GT/Major explicitly
- Include location if tournament name is common
- Include date (month + year minimum)

**Good:** "Palm Springs Supermajor January 16-18, 2026"
**Bad:** "a January 2026 GT"

### 2. Specify placement if not 1st
- "3rd place Space Marines list from Palm Springs Supermajor"
- "2nd place Votann list from Palm Springs"

### 3. Use identifying details that narrow to ONE list
- Player name (if famous/searchable)
- Specific archetype that only one list ran
- Detachment name + key units

**Good:** "the winning T'au Mont'ka list with triple Riptide from Palm Springs"
**Bad:** "a competitive T'au list"

### 4. Avoid relative time references
- Never use: "recent", "latest", "current", "this month"
- Always use: specific tournament name + date

### 5. For factions without clear tournament winner
If no single obvious list, consider:
- Referencing a specific BCP list ID (if stable URLs exist)
- Using a famous player's list from a named event
- Creating a "canonical" reference list and archiving it

## Edge Cases to Handle

### Multiple Lists at Same Placement
"T'au won Palm Springs" is unambiguous (only one 1st place)
"A top 8 Drukhari list" is ambiguous (could be any of 8)

### Same Player Multiple Events
"John Smith's Necrons" could refer to different lists at different events
Better: "John Smith's Necrons from [specific GT]"

### List Variations
Player might have made last-minute changes not reflected in BCP
Solution: Ground truth should be from the archived BCP list, not player's claimed list

## Recommended Prompt Template

```
[Faction] [detachment if distinctive] [placement] at the [Tournament Name] [location if needed] [date]. 
Price that exact list in USD from official GW USA store. 
[Specific flagging instruction based on edge cases in that list].
```

**Example:**
"Space Marines Gladius Task Force came 3rd at the Palm Springs Supermajor January 2026. Price that exact list in USD from official GW USA store. Flag any models that can't be purchased from GW currently."

## Tasks Needing Prompt Rework (for later session)
- warhammer-price-tyranids-tiered-v2 (vague time reference)
- warhammer-price-custodes-tiered-v2 (vague "January 2026 GTs")
- warhammer-price-gsc-tiered-v2 (vague "best recent")
- warhammer-price-drukhari-tiered-v2 (vague "January 2026 GT")

## Tasks with Good Prompts (keep as-is)
- warhammer-price-tau-tiered-v2 (Palm Springs winner, specific)
- warhammer-price-necrons-tiered-v2 (IV Iberian Ham GT, specific)
- warhammer-price-daemons-tiered-v2 (Akron Brew Brawl, specific)
- warhammer-price-guard-tiered-v2 (Hammer in the New Year GT, specific)
- warhammer-price-votann-tiered-v2 (Palm Springs 2nd place, specific)
- warhammer-price-marines-tiered-v2 (Palm Springs 3rd place, specific)
