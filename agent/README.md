# CivicGraph Advisor Agent

**CivicGraph Advisor** is an agentic decision-support system built for Challenge 3 (Community Economic Resilience & Micro-Grants). It assists municipal grant officers in allocating emergency relief funds across commercial corridors using **bidirectional BigQuery Property Graph traversals (GQL)**, **SBA ground-truth fragility checks**, and **Census equity audits**.

---

## Key Features

- **Bidirectional Graph Traversal (GQL):**
  - **Downstream Cascade (`-[:Supplies|DrawsFootfall]->{1,3}`):** Follows supply chains and worker footfall up to 3 hops forward to determine total commerce and jobs protected.
  - **Upstream Vendor Viability (`<-[:Supplies]-`):** Follows supply edges backward to audit key vendor stability and veto grants to applicants whose supply chain is already collapsing.
- **SBA Ground-Truth Fragility:** Detects whether downstream partners carry historical loan charge-offs, amplifying priority for nodes protecting fragile local businesses.
- **Leaf Node vs. Hub Heuristic:** Distinguishes standalone retail leaves (high immediate distress, 0 multiplier) from intermediary supply hubs (moderate distress, high multiplier).
- **Responsible AI Equity Audit:** Audits funding distribution across Census ACS tracts (poverty rates, zero-vehicle transit dependency).
- **The Grant Memo (Output Artifact):** Synthesizes a board-ready 7-part memo meeting all municipal requirements: exact recipient name/address/amount, named cascade with hop distance and link strength, traversal shown (not described), direct defense against the runner-up, probabilistic assumptions, modeled evidence disclosure in one honest line, and tract demographics where the money lands.

---

## Running in Antigravity (Skills)

This agent is packaged as an Antigravity workspace skill at `.agents/skills/micro-grants/` and can be triggered directly as the **`/micro-grants`** slash command.

### 1. In Antigravity IDE or Cloud Shell (`agy`)
When working in this repository, Antigravity automatically detects the skill via `.agents/skills.json`. You can use the slash command or prompt naturally:
- **Slash command:** `/micro-grants`
- *"Run `/micro-grants` on Central Market corridor with a $50,000 budget."*
- *"Evaluate candidate biz_hw_01 against biz_gift_02 and generate an Executive Grant Memo."*
- *"Trace the downstream cascade and check upstream vendor viability for our corridor applicants."*

### 2. Standalone Verification CLI
Run the automated test suite:
```bash
python3 .agents/skills/micro-grants/scripts/verify_skill.py
```

### 3. Standalone Evaluation CLI
```bash
# Output full Markdown memo
python3 .agents/skills/micro-grants/scripts/evaluate.py --budget 50000

# Output structured JSON
python3 .agents/skills/micro-grants/scripts/evaluate.py --budget 50000 --json-only
```

### 4. Running the Local API Server
```bash
bash .agents/skills/micro-grants/scripts/start_api.sh
# Endpoints available at http://localhost:8000 (docs at /docs)
```

---

## Directory Structure

```text
agent/
├── agent.py                  # Core CivicGraphAdvisorAgent class
├── api.py                    # FastAPI server for UI / external consumers
├── prompts.py                # Policy heuristics and memo synthesis prompt
├── requirements.txt          # Python dependencies
└── tools/
    ├── graph_tools.py        # GQL multi-hop traversal & upstream vendor tools
    └── resilience_tools.py   # Portfolio knapsack optimizer & demographic equity audit

.agents/
├── skills.json               # Antigravity skill registry
└── skills/micro-grants/
    ├── SKILL.md              # Main Antigravity skill instructions (/micro-grants)
    ├── scripts/
    │   ├── evaluate.py       # Standalone evaluation CLI
    │   ├── verify_skill.py   # Automated verification script
    │   └── start_api.sh      # FastAPI startup helper
    ├── examples/
    │   ├── sample_candidates.json
    │   └── sample_grant_memo.md
    └── references/
        ├── gql_queries.md    # GQL query templates
        └── methodology.md    # Real vs. Modeled data disclosures
```
