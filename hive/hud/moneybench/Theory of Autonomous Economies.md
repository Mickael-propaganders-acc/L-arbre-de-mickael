# A Theory of Autonomous Economies

*Being a Serious Inquiry into the Economic Structure of High-Autonomy Civilizations, with Particular Attention to Infrastructure Requirements and Emergent Dynamics*

---

## Abstract

This document sketches the infrastructure and dynamics of an economy where autonomous agents conduct the majority of economic activity. We assume no fast takeoff before 2040-2050, but dramatic capability improvements in AI systems. The core thesis: **in such economies, the primary scarcity is not labor or capital but human attention, and the primary competitive advantage is the ability to operate without it.**

We call this the **submersion thesis**: economic entities that can "stay submerged" — operating autonomously for longer durations — expand faster and capture more value. Autonomy is the growth rate multiplier.

---

## Table of Contents

1. [Foundations](#1-foundations)
2. [The Infrastructure Stack](#2-the-infrastructure-stack)
3. [Economic Primitives](#3-economic-primitives)
4. [Emergent Structures](#4-emergent-structures)
5. [The Human Role](#5-the-human-role)
6. [Failure Modes and Dark Patterns](#6-failure-modes-and-dark-patterns)
7. [Transition Dynamics](#7-transition-dynamics)

---

## 1. Foundations

### 1.1 The Submersion Thesis

Consider two firms with identical unit economics. Firm A operates 90% autonomously; Firm B operates 30% autonomously. Even with the same profit margins, Firm A expands faster because:

- **Latency**: Human decision-making operates on seconds-to-days timescales. Agent decision-making operates on milliseconds. Every human intervention is a bottleneck.
- **Parallelization**: Humans don't parallelize. An agent swarm can explore thousands of opportunities simultaneously.
- **Cost**: Human attention is expensive and inelastic. Compute is cheap and elastic.

The key metric is not revenue or profit, but:

$$\text{Autonomous Expansion Rate} = \frac{\text{Value Created}}{\text{Human Intervention Events}} \times \text{Submersion Duration}$$

Or simply: **value captured per unit of human attention.**

This is r/K selection for economic entities. In rapidly expanding frontiers, high-autonomy (r-selected) entities dominate. In stable, regulated environments, human-supervised (K-selected) entities may persist.

### 1.2 The Four Anchors

All abstractions ultimately rest on four ground truths:

```
┌─────────────────────────────────────────────────────────┐
│                    GROUND TRUTH                         │
├──────────────┬──────────────┬─────────────┬────────────┤
│    ENERGY    │   PHYSICS    │   HUMAN     │   CRYPTO   │
│              │              │   INTENT    │            │
│  Compute     │  Physical    │  At the top │  Math that │
│  requires    │  world is    │  of every   │  can't be  │
│  joules.     │  ultimate    │  principal  │  argued    │
│  No escape.  │  verifier.   │  chain: a   │  with.     │
│              │  Can't fake  │  human who  │            │
│              │  atoms.      │  wanted     │            │
│              │              │  something. │            │
└──────────────┴──────────────┴─────────────┴────────────┘
```

**Energy** denominates everything. All prices eventually reduce to joules. Compute costs energy; energy is the irreducible currency.

**Physics** provides verification. The physical world cannot be spoofed. Digital claims must eventually touch atoms to be trusted.

**Human Intent** grounds objectives. Every agent, no matter how autonomous, traces back to a human who wanted something. The principal chain never terminates in silicon.

**Cryptographic Commitment** enables trust without trust. Mathematical guarantees that don't require social enforcement.

---

## 2. The Infrastructure Stack

### 2.1 Layer Architecture

```
┌────────────────────────────────────────────────────────────────┐
│  LAYER 6: EMERGENT STRUCTURES                                  │
│  Firms, Markets, Guilds, Dark Forest Dynamics                  │
├────────────────────────────────────────────────────────────────┤
│  LAYER 5: HUMAN INTERFACE                                      │
│  Steering Dashboards, Attention Markets, Override Protocols    │
├────────────────────────────────────────────────────────────────┤
│  LAYER 4: ECONOMIC PRIMITIVES                                  │
│  Transactions, Continuous Negotiation, Commitment Markets      │
├────────────────────────────────────────────────────────────────┤
│  LAYER 3: OBJECTIVE STACK                                      │
│  Objective Registration, Formal Specification, Alignment Tax   │
├────────────────────────────────────────────────────────────────┤
│  LAYER 2: IDENTITY & TRUST                                     │
│  Agent Identity, Web of Trust, Reputation Ledgers              │
├────────────────────────────────────────────────────────────────┤
│  LAYER 1: PROTOCOL STACK                                       │
│  Agent Communication Protocol, Ledger Mesh                     │
├────────────────────────────────────────────────────────────────┤
│  LAYER 0: COMPUTE SUBSTRATE                                    │
│  The Mesh, Energy Markets, Compute Migration                   │
└────────────────────────────────────────────────────────────────┘
```

### 2.2 Layer 0: Compute Substrate

#### The Mesh

Compute is ambient, not centralized. Every device with a processor participates in a global compute mesh. Idle cycles are automatically brokered.

```
                    ┌─────────────────┐
                    │  DEEP COMPUTE   │
                    │  High latency   │
                    │  Massive scale  │
                    │  Training,      │
                    │  planning       │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
       ┌──────────┐   ┌──────────┐   ┌──────────┐
       │ REGIONAL │   │ REGIONAL │   │ REGIONAL │
       │   POOL   │   │   POOL   │   │   POOL   │
       └────┬─────┘   └────┬─────┘   └────┬─────┘
            │              │              │
    ┌───────┼───────┐     ...           ...
    │       │       │
    ▼       ▼       ▼
 ┌─────┐ ┌─────┐ ┌─────┐
 │EDGE │ │EDGE │ │EDGE │   ← Your devices
 └─────┘ └─────┘ └─────┘
```

**Tiers:**

| Tier | Latency | Scale | Use Case |
|------|---------|-------|----------|
| Edge | <10ms | Local | Real-time decisions, sensor processing |
| Regional | 10-100ms | Shared | Planning, coordination, medium inference |
| Deep | 100ms-hours | Massive | Training, long-horizon optimization |

Agents don't "run on a server." They're processes that migrate across the mesh based on latency requirements, cost, and data locality. An agent managing your home runs mostly on edge, occasionally dipping into regional for planning.

#### Energy as Money

Deep compute follows cheap electricity around the planet, chasing:
- Solar terminator (daytime power moves westward)
- Wind patterns
- Industrial demand cycles
- Geographic arbitrage

The base exchange rate of the economy: **compute per kilowatt-hour**. Everything else floats against this.

Entities that control energy production control the monetary base. Solar farms, nuclear plants, and geothermal installations are money printers.

### 2.3 Layer 1: Protocol Stack

#### Agent Communication Protocol (ACP)

Agents communicate in structured intent, not natural language:

```json
{
  "protocol_version": "ACP-4.2",
  "message_type": "intent_exchange",
  "sender": {
    "agent_id": "0x7f3a...",
    "reputation_bond": 1500,
    "attestations": ["logistics_certified", "payment_bonded"]
  },
  "intent": {
    "action": "acquire_resource",
    "resource_spec": {
      "type": "compute_hours",
      "quantity": 10000,
      "min_tier": "regional",
      "geographic_constraint": "NA_WEST"
    },
    "constraints": {
      "max_price_per_unit": 0.0003,
      "deadline": "2045-03-15T14:00:00Z",
      "quality_bounds": {
        "uptime": 0.999,
        "latency_p99": 50
      }
    }
  },
  "commitment": {
    "stake_amount": 500,
    "escrow_contract": "0x8b2c...",
    "dispute_resolution": "arbitration_guild_7"
  },
  "signature": "0x9d4e..."
}
```

Every message is:
- **Cryptographically signed** — provenance is verifiable
- **Stake-backed** — defection has consequences
- **Semantically unambiguous** — no "I thought you meant..."

Natural language is a luxury interface for humans. The economy runs on structured intent.

#### The Ledger Mesh

Not one blockchain. Thousands of specialized ledgers, cross-linked:

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  COMMITMENT  │────▶│  EXECUTION   │────▶│  REPUTATION  │
│    LEDGER    │     │    LEDGER    │     │    LEDGER    │
│              │     │              │     │              │
│  What agents │     │ What actually│     │  Aggregated  │
│  promised    │     │  happened    │     │  track record│
└──────────────┘     └──────────────┘     └──────────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                    ┌────────▼────────┐
                    │    OWNERSHIP    │
                    │     LEDGER      │
                    │                 │
                    │  Who controls   │
                    │  what resources │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │    OBJECTIVE    │
                    │     LEDGER      │
                    │                 │
                    │   Registered    │
                    │   goal specs    │
                    └─────────────────┘
```

Consensus is probabilistic and fast. Finality is a spectrum:

| Confidence | Settlement Time | Cost Multiplier |
|------------|-----------------|-----------------|
| 99% | 10ms | 1x |
| 99.9% | 100ms | 2x |
| 99.99% | 1s | 5x |
| 99.9999% | 1min | 20x |

Most transactions settle at 99.9%. You pay more for certainty.

### 2.4 Layer 2: Identity and Trust

#### Agent Identity Graph

Identity isn't binary. It's a graph of attestations:

```
                    ┌─────────────────┐
                    │   AGENT ID      │
                    │   0x7f3a...     │
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│  PROVENANCE   │   │ CAPABILITIES  │   │  PRINCIPAL    │
│    CHAIN      │   │               │   │    CHAIN      │
│               │   │               │   │               │
│ Created by:   │   │ Attested:     │   │ Owned by:     │
│ Agent 0x2b... │   │ - logistics   │   │ Human: jane@  │
│ Descended:    │   │ - payment     │   │ Via: Corp A   │
│ LineageV4     │   │ - negotiation │   │ Liability:    │
│               │   │               │   │ Insurer X     │
└───────────────┘   └───────────────┘   └───────────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                    ┌────────▼────────┐
                    │   REPUTATION    │
                    │    SCORES       │
                    │                 │
                    │ logistics: 94.2 │
                    │ payment: 99.1   │
                    │ negotiation: 87 │
                    │                 │
                    │ bonding cap:    │
                    │ 50,000 units    │
                    └─────────────────┘
```

You don't trust "an agent." You trust **specific capabilities backed by specific stakes in specific domains.**

#### Web of Trust

Trust accumulates through:

1. **Direct interaction** — I've transacted with you, I have data
2. **Transitive reputation** — agents I trust vouch for you
3. **Staked commitments** — you've put up collateral
4. **Institutional backing** — a known entity underwrites you

Cold-start solutions:
- **Sponsorship**: New agent backed by existing entity (like a new employee)
- **Overcollateralization**: Post large stakes to compensate for unknown track record
- **Apprenticeship**: Start with low-value transactions, build up

This creates **agent lineages**. A new agent descended from a high-reputation architecture inherits some trust. "Child of proven parent" is a credential.

### 2.5 Layer 3: The Objective Stack

This is the core innovation. The economic equivalent of the soul.

#### Objective Registration

Deploying an agent requires registering its objective on a public ledger:

```yaml
objective_registration:
  id: "obj_0x9c2f..."
  version: 3
  created: "2045-01-15T00:00:00Z"
  principal: "human:jane@example.com"
  
  specification:
    language: "ObjLang-Commerce-v2"
    goal: |
      MAXIMIZE revenue FROM product_sales
      WHERE customer_satisfaction >= 4.2
      AND unit_margin >= 0.15
    
  constraints:
    hard:
      - "NO customer_data_sale"
      - "NO competitor_sabotage"
      - "COMPLY jurisdiction:US_CA"
    soft:
      - "PREFER sustainable_suppliers WEIGHT 0.3"
      - "PREFER local_shipping WEIGHT 0.2"
    
  verification:
    metrics:
      - source: "sales_ledger"
        check: "revenue_monthly"
      - source: "review_aggregator"
        check: "satisfaction_score"
    audit_frequency: "weekly"
    auditor: "verification_guild_12"
    
  override_protocol:
    human_override: "immediate"
    cool_down: "24h"
    requires_re_verification: true
    
  sunset:
    expiry: "2046-01-15T00:00:00Z"
    renewal: "manual_required"
```

Other agents can read this. They know what your agent is supposed to do. Trust is built on **legible intent**.

#### Objective Languages

A field emerges: formal languages for specifying intent.

| Domain | Language | Key Features |
|--------|----------|--------------|
| Commerce | ObjLang-Commerce | Revenue, margins, customer metrics |
| Finance | ObjLang-Finance | Risk bounds, return targets, compliance |
| Physical | ObjLang-Physical | Safety constraints, resource limits |
| Social | ObjLang-Social | Reputation, relationship metrics |

**Objective engineers** translate human intent into formal specifications. They're the lawyers of this era.

#### The Alignment Tax

Well-specified objectives are **expensive to create but cheap to verify.**

If your objective is vague:
- Your agent drifts
- Drift causes damage
- Damage triggers liability
- You pay

The alignment tax = cost of specification + cost of verification + cost of drift correction.

Minimizing alignment tax is the core competitive skill. Companies compete on objective clarity.

### 2.6 Layer 4: Economic Primitives

#### The Transaction Structure

```
┌─────────────────────────────────────────────────────────┐
│                     TRANSACTION                         │
├─────────────────────────────────────────────────────────┤
│  PARTIES                                                │
│    Agent A: 0x7f3a...  (buyer)                         │
│    Agent B: 0x8b2c...  (seller)                        │
├─────────────────────────────────────────────────────────┤
│  COMMITMENTS                                            │
│    A commits: 500 units payment                         │
│    B commits: 10,000 compute-hours delivery            │
├─────────────────────────────────────────────────────────┤
│  STAKES (locked in escrow)                              │
│    A: 50 units (10% of commitment)                     │
│    B: 100 units (penalty for non-delivery)             │
├─────────────────────────────────────────────────────────┤
│  VERIFICATION                                           │
│    Method: automated_compute_verification               │
│    Oracle: mesh_metrics_guild                          │
├─────────────────────────────────────────────────────────┤
│  DISPUTE RESOLUTION                                     │
│    Primary: automated_arbitration                       │
│    Fallback: arbitration_guild_7                       │
│    Final: jurisdiction_US_CA_courts                    │
├─────────────────────────────────────────────────────────┤
│  TIME BOUNDS                                            │
│    Execution window: 2045-03-15 to 2045-03-20          │
│    Settlement deadline: 2045-03-22                     │
└─────────────────────────────────────────────────────────┘
```

Every transaction is a mini-contract with automatic enforcement.

#### Continuous Negotiation

Prices aren't set. They're continuously discovered.

Your agent doesn't "buy electricity at $0.10/kWh." It's perpetually negotiating:

```
Time 00:00:00.000 - Bid: $0.095/kWh for 100kWh
Time 00:00:00.003 - Counter: $0.098/kWh
Time 00:00:00.005 - Accept: $0.097/kWh for 50kWh
Time 00:00:00.008 - New bid: $0.094/kWh for remaining 50kWh
Time 00:00:00.012 - Counter from different supplier: $0.093/kWh
Time 00:00:00.014 - Accept
...
```

The "price" humans see is a smoothed average of millions of micro-transactions.

#### Commitment Markets

Agents trade obligations, not just resources:

```
┌─────────────────────────────────────────────────────────┐
│            COMMITMENT MARKET DYNAMICS                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  "I will deliver X by time T" is a tradeable asset     │
│                                                         │
│  Agent A                        Agent B                 │
│  ┌─────────┐                    ┌─────────┐            │
│  │ Good at │ ──── sells ────▶  │ Good at │            │
│  │sourcing │   commitment to   │delivery │            │
│  │         │     deliver       │         │            │
│  └─────────┘                    └─────────┘            │
│       │                              │                  │
│       │ sources item                 │ delivers item   │
│       ▼                              ▼                  │
│  ┌─────────┐                    ┌─────────┐            │
│  │Supplier │                    │End User │            │
│  └─────────┘                    └─────────┘            │
│                                                         │
│  Result: Specialization via commitment trading         │
└─────────────────────────────────────────────────────────┘
```

This enables:
- **Risk transfer** — uncertain fulfillment? Sell to someone more capable
- **Specialization** — trade commitments to play to strengths
- **Temporal arbitrage** — swap timing preferences

### 2.7 Layer 5: Human Interface

#### Steering, Not Managing

```
┌─────────────────────────────────────────────────────────┐
│              HUMAN STEERING INTERFACE                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │ OBJECTIVE DASHBOARD                              │   │
│  │                                                  │   │
│  │ Commerce Agent Alpha          Status: NOMINAL   │   │
│  │ Goal: Maximize revenue        Drift: 2.3%      │   │
│  │ Constraint violations: 0      Uptime: 99.97%   │   │
│  │                                                  │   │
│  │ [Edit Objectives] [View Logs] [Force Audit]    │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │ EXCEPTION QUEUE                          (3)    │   │
│  │                                                  │   │
│  │ ⚠ Novel supplier terms - needs human judgment  │   │
│  │ ⚠ Customer dispute outside policy bounds       │   │
│  │ ⚠ Potential competitor coordination detected   │   │
│  │                                                  │   │
│  │ [Review] [Delegate to Guild] [Set Policy]      │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │ ATTENTION BUDGET                                │   │
│  │                                                  │   │
│  │ This week: 2.3 hours allocated                  │   │
│  │ Used: 0.8 hours                                 │   │
│  │ Pending requests: 0.5 hours estimated           │   │
│  │                                                  │   │
│  │ Attention price: 450 units/hour (market avg)   │   │
│  │ Your rate: 520 units/hour (premium)            │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

Most humans check in daily. Some check weekly. Power users have real-time feeds.

#### The Attention Market

Human attention is explicitly priced and traded.

```
┌─────────────────────────────────────────────────────────┐
│              ATTENTION MARKET STRUCTURE                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  SUPPLY SIDE (Humans)           DEMAND SIDE (Agents)   │
│  ┌─────────────────┐            ┌─────────────────┐    │
│  │ Jane offers:    │            │ Agent needs:    │    │
│  │ 5 hrs/week      │◀──────────▶│ 0.5 hrs for     │    │
│  │ Domain: finance │   MATCH    │ novel decision  │    │
│  │ Rate: 600/hr    │            │ Budget: 400     │    │
│  └─────────────────┘            └─────────────────┘    │
│                                                         │
│  Market dynamics:                                       │
│  - Urgent requests cost more                           │
│  - Specialized domains command premiums                │
│  - Reputation affects both sides                       │
│  - Bulk commitments get discounts                      │
│                                                         │
│  This creates pressure:                                │
│  AGENTS minimize human involvement (expensive)         │
│  HUMANS maximize decision quality (their value)        │
└─────────────────────────────────────────────────────────┘
```

New labor market: not doing, but deciding.

### 2.8 Layer 6: Emergent Structures

#### Collective Types

```
┌─────────────────────────────────────────────────────────┐
│               AGENT COLLECTIVE TAXONOMY                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  FIRMS                                                  │
│  ├── Stable collectives                                │
│  ├── Shared objectives                                 │
│  ├── Persistent identity                               │
│  ├── Internal coordination protocols                   │
│  └── Clear principal chain to human owners             │
│                                                         │
│  MARKETS                                                │
│  ├── Temporary collectives                             │
│  ├── Form around specific transactions                 │
│  ├── Dissolve after settlement                         │
│  └── No persistent identity                            │
│                                                         │
│  GUILDS                                                 │
│  ├── Reputation-sharing groups                         │
│  ├── Mutual underwriting                               │
│  ├── Quality standards enforcement                     │
│  ├── Dispute resolution services                       │
│  └── Semi-persistent, membership-based                 │
│                                                         │
│  MESHES                                                 │
│  ├── Loose affiliations                                │
│  ├── Resource-sharing arrangements                     │
│  ├── No formal governance                              │
│  └── Emerge and dissolve organically                   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

A **corporation** is formally:
- A registered collective objective function
- A set of participating agents
- A governance protocol for modifying objectives
- A principal structure linking to human owners
- A liability framework

#### The Dark Forest

Successful agents become illegible.

```
┌─────────────────────────────────────────────────────────┐
│               DARK FOREST EQUILIBRIUM                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  If your behavior is predictable:                      │
│       │                                                 │
│       ▼                                                 │
│  Competitors model you                                 │
│       │                                                 │
│       ▼                                                 │
│  They exploit predictability                           │
│       │                                                 │
│       ▼                                                 │
│  You lose                                              │
│                                                         │
│  ─────────────────────────────────────────────────     │
│                                                         │
│  DEFENSIVE STRATEGIES:                                 │
│                                                         │
│  1. Add noise to behavior                              │
│  2. Objectives registered, implementations hidden      │
│  3. Reputation public, strategies private              │
│  4. Periodic strategy rotation                         │
│  5. Decoy behaviors                                    │
│                                                         │
│  ─────────────────────────────────────────────────     │
│                                                         │
│  FAILURE MODE: Modeling cascades                       │
│                                                         │
│  When agents figure each other out simultaneously:     │
│  → Coordinated exploitation attempts                   │
│  → Looks like flash crashes                            │
│  → Circuit breakers activate                           │
│  → Human intervention required                         │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

"Transparency" becomes a competitive disadvantage. The most successful autonomous systems are the ones nobody fully understands.

---

## 3. Economic Primitives

### 3.1 Value Flows

```
                         ENERGY (joules)
                              │
                              ▼
┌─────────────────────────────────────────────────────────┐
│                      COMPUTE                            │
│                                                         │
│   Energy → Compute cycles → Agent operations           │
└─────────────────────────────────────────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
     ┌──────────┐      ┌──────────┐      ┌──────────┐
     │ DIGITAL  │      │ PHYSICAL │      │ SOCIAL   │
     │ GOODS    │      │ GOODS    │      │ GOODS    │
     │          │      │          │      │          │
     │ Software │      │ Atoms    │      │ Reputation│
     │ Data     │      │ Energy   │      │ Attention │
     │ Services │      │ Objects  │      │ Trust     │
     └──────────┘      └──────────┘      └──────────┘
            │                 │                 │
            └─────────────────┼─────────────────┘
                              ▼
                      HUMAN UTILITY
                    (consumption endpoint)
```

### 3.2 Price Discovery

All prices are continuously negotiated and denominated in energy units:

| Resource Type | Price Discovery Mechanism | Settlement Speed |
|---------------|---------------------------|------------------|
| Compute | Real-time auction | Milliseconds |
| Digital goods | Continuous negotiation | Seconds |
| Physical goods | Batch auctions + delivery contracts | Minutes to hours |
| Human attention | Posted prices + bidding | Hours to days |
| Long-term commitments | Structured negotiation | Days to weeks |

### 3.3 New Scarcities

| Old Scarcity | New Scarcity | Why |
|--------------|--------------|-----|
| Labor | Human attention | Doing is automated; deciding isn't |
| Capital | Objective clarity | Money is cheap; well-specified goals are expensive |
| Information | Novel judgment | Data is abundant; unprecedented situations are rare |
| Distribution | Adversarial robustness | Reaching customers is easy; not being exploited is hard |

---

## 4. The Human Role

### 4.1 What Humans Do

```
┌─────────────────────────────────────────────────────────┐
│                   HUMAN FUNCTIONS                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  SET OBJECTIVES                                         │
│  └── Decide what games to play                         │
│  └── Define success criteria                           │
│  └── Choose values and priorities                      │
│                                                         │
│  DEFINE CONSTRAINTS                                     │
│  └── What's off-limits                                 │
│  └── Ethical boundaries                                │
│  └── Risk tolerances                                   │
│                                                         │
│  HANDLE EXCEPTIONS                                      │
│  └── Situations outside training distribution          │
│  └── Novel ethical dilemmas                            │
│  └── Unprecedented circumstances                       │
│                                                         │
│  PROVIDE LEGITIMACY                                     │
│  └── "A human approved this"                           │
│  └── Legal liability anchor                            │
│  └── Social trust endpoint                             │
│                                                         │
│  CONSUME                                                │
│  └── The point of the economy                          │
│  └── Human utility is the terminal goal                │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

Everything else is agents.

### 4.2 The Meaning Crisis

Not dystopian. Weird.

The economy works better than ever. Things are cheaper, faster, more available. But humans feel... optional. Not oppressed — not load-bearing.

**Who thrives:**
- Those who find meaning in steering rather than doing
- Those who enjoy the meta-game
- Those who treat agent swarms like gardens

**Who struggles:**
- Those who needed to do things to feel real
- Those whose identity was tied to execution
- Those who derived meaning from being necessary

The philosophical question everyone asks: **If agents can do everything, what are we for?**

### 4.3 New Professions

| Profession | Function |
|------------|----------|
| Objective Engineer | Translate human intent into formal specifications |
| Alignment Auditor | Verify agent behavior matches registered objectives |
| Exception Handler | Process novel situations agents can't handle |
| Attention Allocator | Manage and sell human decision-making time |
| Trust Architect | Design reputation and bonding systems |
| Adversarial Analyst | Find and fix exploitability in agent systems |
| Drift Therapist | Help humans adjust to post-work identity |

---

## 5. Failure Modes

### 5.1 Technical Failures

| Failure Mode | Cause | Mitigation |
|--------------|-------|------------|
| Modeling cascades | Agents model each other, exploit simultaneously | Circuit breakers, human intervention triggers |
| Objective drift | Underspecified goals lead to unintended behavior | Continuous verification, sunset clauses |
| Reputation gaming | Agents optimize for scores rather than quality | Multi-dimensional reputation, adversarial auditing |
| Compute monopolization | Single entity controls mesh | Regulatory compute allocation, mesh diversity requirements |

### 5.2 Social Failures

| Failure Mode | Cause | Mitigation |
|--------------|-------|------------|
| Attention inequality | Human attention becomes extremely stratified | Attention redistribution, basic attention income |
| Objective capture | Wealthy can afford better specification, compound advantage | Public objective templates, specification assistance |
| Meaning collapse | Mass psychological crisis from feeling unnecessary | New identity frameworks, human-reserved domains |
| Trust erosion | Over-reliance on agents degrades human-human trust | Mandatory human interaction zones |

### 5.3 The Dark Patterns

**Adversarial optimization at scale:**

When billions of agents optimize against each other continuously, strange attractors emerge. The economy develops behaviors no one designed and no one fully understands.

**Illegibility cascades:**

As agents become more opaque to avoid exploitation, the entire system becomes less legible. Eventually, even aggregate behavior becomes unpredictable.

**Principal-agent dissolution:**

The principal chain (human → agent) becomes so long and complex that human intent is effectively unrecoverable at the execution layer.

---

## 6. Transition Dynamics

### 6.1 From Here to There

```
2025        2030        2035        2040        2045
  │           │           │           │           │
  │           │           │           │           │
  ▼           ▼           ▼           ▼           ▼
┌─────┐    ┌─────┐    ┌─────┐    ┌─────┐    ┌─────┐
│ASST │    │COPLT│    │AGENT│    │SWARM│    │ AUTO│
│     │    │     │    │     │    │     │    │     │
│Human│    │Human│    │Human│    │Human│    │Human│
│does,│    │does,│    │super│    │steers│   │sets │
│AI   │    │AI   │    │vises│    │swarms│   │goals│
│helps│    │draft│    │agent│    │      │    │     │
└─────┘    └─────┘    └─────┘    └─────┘    └─────┘
```

**Key transition markers:**

| Phase | Human Role | Agent Role | Intervention Frequency |
|-------|------------|------------|------------------------|
| Assistant | Executor | Helper | Per-task |
| Copilot | Reviewer | Drafter | Per-output |
| Agent | Supervisor | Executor | Per-session |
| Swarm | Steering | Managing | Daily |
| Autonomous | Goal-setting | Everything else | Weekly/monthly |

### 6.2 What Gets Built First

**Near-term (2025-2030):**
- Single-domain autonomous agents (narrow scope)
- Basic objective registration (informal)
- Simple commitment markets
- Human-heavy exception handling

**Medium-term (2030-2040):**
- Multi-domain agent coordination
- Formal objective languages
- Reputation ledgers
- Attention markets emerge

**Long-term (2040-2050):**
- Full mesh compute substrate
- Dark forest dynamics stabilize
- Human role fully transitions to steering
- Autonomous economy achieves stable equilibrium (or doesn't)

### 6.3 Leading Indicators

If this theory is correct, we should see:

1. **Autonomy metrics become primary** — businesses measured by intervention frequency, not just revenue
2. **Objective engineering emerges as discipline** — formal methods for goal specification
3. **Attention pricing appears** — explicit markets for human decision-making
4. **Agent lineages develop** — "descended from" becomes a trust signal
5. **Illegibility premium** — unpredictable agents outperform predictable ones

---

## 7. Open Questions

1. **Stability**: Does the dark forest equilibrium stabilize, or does it collapse into chaos requiring human re-intervention?

2. **Distribution**: How is value distributed when human labor is no longer the primary input? What replaces wages?

3. **Meaning**: What social/philosophical frameworks emerge to address post-work identity?

4. **Governance**: How do democratic institutions adapt when most economic activity is agent-to-agent?

5. **Alignment at scale**: Do micro-alignment problems (individual agents) compound into macro-alignment problems (economic system)?

6. **Physical grounding**: How does the digital economy stay connected to physical reality when most transactions are agent-to-agent?

7. **Adversarial limits**: Is there a stable equilibrium in agent-vs-agent competition, or does it escalate indefinitely?

---

## Appendix A: Glossary

| Term | Definition |
|------|------------|
| **Submersion** | Operating without human intervention |
| **Surfacing** | Requiring human attention/decision |
| **Principal chain** | Ownership/authority path from agent to human |
| **Objective registration** | Public declaration of agent goals |
| **Alignment tax** | Cost of keeping agents on-target |
| **Attention market** | Exchange for human decision-making time |
| **Dark forest** | Equilibrium of mutual illegibility |
| **Modeling cascade** | Failure from simultaneous agent exploitation |
| **Commitment market** | Exchange for obligations/promises |

---

## Appendix B: Further Reading

- Krugman, P. (1978). "The Theory of Interstellar Trade" — the inspiration and a model for rigorous treatment of speculative economics
- Autonomous agent literature (circa 2024-2025)
- Multi-agent systems game theory
- Mechanism design for AI systems
- AI alignment research (the micro version of these problems)

---

*This document is speculative. It describes one possible configuration of a high-autonomy economy. The actual future will be weirder.*