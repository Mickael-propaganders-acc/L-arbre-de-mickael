# Goals

High-level clusters of values/metrics that ehoy tracks and optimizes toward. Each cluster gets its own folder with a `METRIC.md` definition file, optional reference docs, and a `log/` for completed analyses.

## How Metrics Work

- **Frontmatter for lazy-loading:** Each METRIC.md has short frontmatter (name, description, unit, relevance tags). Agents scan all frontmatter to decide relevance, then only load full files for the 1-3 metrics that apply to the current task.
- **Release valve:** When the metric for a task is domain-obvious (SEO traffic, test speed, API latency), agents propose a reasonable default and proceed. Confirm with Minh but don't block on formal METRIC.md treatment.
- **Quantification as suggestion:** Each metric has a default measurement heuristic. Treat it as a starting point, not a rigid formula. Allow common sense for edge cases and reasonable interpretations.
- **Iterable:** Metrics are meant to be added, modified, and retired over time. Start with the confirmed clusters below and expand as new domains mature.

## Active Clusters

| Cluster | Folder | What it measures | Primary unit |
|---------|--------|-----------------|-------------|
| **Health** | `metrics/health/` | Human biological substrate — sleep, activity, HRV, stress-to-recovery | Oura scores + hours |
| **EV / Decision Quality** | `metrics/ev/` | Whether decisions run through EV framework and whether outcomes match predictions | $ and hours |
| **Ehoy Autonomy** | `metrics/ehoy-autonomy/` | How autonomously agents operate for a given objective | Human messages per task, token ratio |
| **Ehoy Understanding** | `metrics/ehoy-understanding/` | Depth and breadth of agent knowledge about Minh | Triage Alignment Score (NDCG) |
| **Relationships** | `metrics/relationships/` | Proactive relational investment, not just obligation clearance | TBD (needs flesh-out session, #547) |

## Reference

- `metrics-draft.md` — initial sweep of 12 candidate metrics from 5 subagents (raw research, not canonical)
- `metrics-todo-crossref.md` — mapping of which tasks target which metrics

## Design Context

Designed in #main thread 2026-03-21 (#543 semi-auto ehoy). Philosophy: everything in plain MDs, no special code, metrics are what Minh iterates on instead of tasks. Agents generate tasks FROM metrics. See thread for full rationale.
