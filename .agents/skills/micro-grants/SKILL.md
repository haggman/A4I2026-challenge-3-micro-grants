---
name: micro-grants
description: >-
  Decision-support copilot and grant allocation advisor for municipal commercial corridors.
  Triggered directly by the /micro-grants slash command or when evaluating emergency micro-grant
  applicants, running BigQuery Property Graph multi-hop GQL traversals (Supplies, DrawsFootfall),
  checking upstream vendor viability and SBA loan fragility, auditing census tract demographic equity,
  or synthesizing defensible Executive Grant Recommendation Memos.
---

# Micro-Grants Advisor Skill (`/micro-grants`)

The **Micro-Grants Advisor** skill (`/micro-grants`) enables Antigravity to act as a principal economic resilience analyst for municipal grant officers. Rather than allocating scarce relief funds ($50,000 budget) to businesses based merely on isolated distress or simple centrality scores, this skill models commercial corridors as living property graphs to maximize **downstream economic continuity**.

---

## Slash Command & Triggers

### 1. Direct Slash Command
Type `/micro-grants` in the Antigravity chat box:
```text
/micro-grants
/micro-grants evaluate Central Market corridor with $50,000 budget
/micro-grants test
/micro-grants compare biz_hw_01 against biz_gift_02
```

### 2. Semantic Triggers
Activate this skill whenever the user asks to:
- Evaluate, rank, or allocate relief grants among commercial corridor applicants.
- Trace downstream supply or footfall cascades (`-[:Supplies]->{1,3}`, `-[:DrawsFootfall]->`).
- Verify upstream vendor solvency and prevent wasted relief (`<-[:Supplies]-`).
- Compare an intermediary supply hub against an isolated retail leaf node.
- Audit demographic equity and poverty thresholds across census tracts.
- Generate or format an **Executive Grant Recommendation Memo**.
- Test or run the Challenge 3 agent pipeline in Antigravity IDE, CLI (`agy`), or Cloud Shell.

---

## Skill Capabilities & Architecture

| Component | Function | Implementation |
|---|---|---|
| **Downstream Cascade Traversal** | Forward multi-hop graph walk (`{1,3}`) | `agent.tools.graph_tools.trace_downstream_cascade` |
| **Upstream Vendor Viability** | Backward graph audit (`<-[:Supplies]-`) | `agent.tools.graph_tools.check_upstream_vendors` |
| **Fragility Detection** | Ground-truth failure check via SBA records | `agent.tools.graph_tools.CORRIDOR_BENCHMARK_DATA` / BigQuery |
| **Portfolio Optimizer** | Knapsack grant allocation & reserve management | `agent.tools.resilience_tools.optimize_grant_portfolio` |
| **Demographic Equity Audit** | ACS census tract poverty & transit audit | `agent.tools.resilience_tools.audit_demographic_equity` |
| **Memo Synthesizer** | Assembles defensible executive grant memo | `agent.agent.CivicGraphAdvisorAgent` |

---

## Quick Start & Verification

### 1. Run Automated Skill Verification
Validate the entire pipeline in seconds:
```bash
python3 .agents/skills/micro-grants/scripts/verify_skill.py
```

### 2. Run an Evaluation CLI
Run an evaluation with custom budget and candidate parameters:
```bash
# Markdown Grant Memo to stdout:
python3 .agents/skills/micro-grants/scripts/evaluate.py --budget 50000

# JSON payload for data inspection or API integration:
python3 .agents/skills/micro-grants/scripts/evaluate.py --budget 50000 --json-only

# Save output to a specific file:
python3 .agents/skills/micro-grants/scripts/evaluate.py --budget 50000 --output ./memo.md
```

### 3. Launch the API Service
To test with a web UI or external frontend:
```bash
bash .agents/skills/micro-grants/scripts/start_api.sh
# Endpoints available at http://localhost:8000/docs
```

---

## Step-by-Step Procedure for Antigravity

When tasked with analyzing corridor relief or answering a grant officer's query, follow these steps:

### Step 1: Identify Candidates & Corridor Parameters
Determine the commercial corridor (e.g., `Central Market`, `Mission Street`, `Chinatown`) and candidate IDs under consideration:
- Default candidates: `biz_hw_01` (Central City Hardware), `biz_gift_02` (Market Artisan Gifts), `biz_bakery_03` (Golden Gate Bakery).
- See sample data in [sample_candidates.json](./examples/sample_candidates.json).

### Step 2: Execute Bidirectional Graph Analysis
1. **Downstream Cascade:** Run `trace_downstream_cascade(candidate_id, max_hops=3)`.
   - Measure number of downstream hops and dependent businesses.
   - Check if downstream partners carry SBA loan charge-offs (`has_sba_charge_off: True`).
2. **Upstream Vendor Health:** Run `check_upstream_vendors(candidate_id)`.
   - Ensure the applicant's key suppliers are not on the verge of bankruptcy.
   - If upstream suppliers are failing, flag the applicant as high risk for wasted funding.

### Step 3: Optimize Portfolio & Audit Equity
1. Call `optimize_grant_portfolio(budget, evaluations)` to allocate funds.
   - Ensure funds target high-multiplier intermediary hubs rather than low-impact leaf nodes.
   - Maintain a contingency reserve ($10,000–$15,000) for supply shocks.
2. Call `audit_demographic_equity(tract_ids)` to evaluate poverty and transit access in the target census tracts.

### Step 4: Synthesize the Output Artifact (The Grant Memo)

Whatever else your agent does, it **must** produce the **Grant Memo**—something a grant officer could take into a meeting on Friday without asking a follow-up question. Format the output artifact strictly around these 7 core requirements:

1. **Which business, by name and address, and how much**:
   - Explicit recipient name, street address, census tract, and recommended dollar grant amount.
   - Overall portfolio budget and contingency reserve retained.

2. **What it protects—the cascade, named: which businesses, at what distance in hops, and how strong each link is**:
   - Named downstream dependent businesses at each hop distance (Hop 1, Hop 2, Hop 3).
   - Numerical link strength / intensity (e.g., input purchase share, footfall draw).
   - Downstream fragility flags (e.g., active SBA charge-offs or loan restructurings).
   - Aggregate network impact: number of insulated businesses, preserved workforce jobs, and corridor commerce volume.

3. **The traversal itself, shown. Not described—shown**:
   - Direct visual/textual graph diagram (indented ASCII / Mermaid tree) showing the precise traversal path from the target node through each downstream hop, complete with edge types (`-[:Supplies]->`, `-[:DrawsFootfall]->`), link weights, and nodes.
   - The exact GQL property graph traversal pattern executed.

4. **Why this one and not the runner-up. There is always a runner-up, and the comparison *is* the argument**:
   - Name the top bypassed applicant (typically the applicant with the highest raw distress score).
   - Head-to-head comparative contrast table (Hub vs. Leaf Node, Downstream Hops, Downstream Fragility, Upstream Solvency, Multiplier).
   - Demonstrates that funding the runner-up saves only 1 isolated storefront, whereas funding the recipient insulates an entire multi-firm corridor supply web.

5. **What you are assuming. A grant changes a probability, not an outcome. Say what you think it changes**:
   - Explicit baseline failure probability without the grant (e.g. 62% over 6 months).
   - Estimated failure probability with the grant (e.g. reduced to 18%, a +44 percentage point marginal survival probability shift).
   - Downstream transmission assumption across the cascade.
   - Explicit statement of boundary conditions (liquidity bridge vs. macro rent/demand shocks).

6. **Which parts of the evidence are modeled, in one honest line**:
   - Exactly one honest sentence delineating observed ground-truth administrative data (registry, addresses, SBA loan statuses) from modeled benchmark estimates (BEA I-O coefficients, synthetic LEHD footfall flows).

7. **Who the neighborhood is—tract demographics for where the money lands**:
   - Census tract ID(s) where the funding lands.
   - Tract poverty rate, median household income, and zero-vehicle transit dependency rate.
   - Demographic equity compliance summary demonstrating alignment with municipal high-need criteria.

Review the complete reference artifact in [sample_grant_memo.md](./examples/sample_grant_memo.md).

---

## Detailed References

- [BigQuery GQL Traversal Reference](./references/gql_queries.md): Native GQL syntax, edge directions, and traversal patterns.
- [Methodology & Ground Truth](./references/methodology.md): Technical breakdown of real vs. modeled data and decision heuristics.
