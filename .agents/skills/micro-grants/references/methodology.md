# CivicGraph Advisor Methodology & Ground Truth Reference

## Measured Data vs. Modeled Data

To satisfy Challenge 3 judging criteria and responsible AI rigor, CivicGraph Advisor explicitly differentiates ground truth measurements from modeled relationships:

### 1. Ground Truth (Measured)
* **Businesses & Locations:** Real registered businesses published by the City of San Francisco (PDDL license) with verified NAICS industry codes and geographic coordinates.
* **Corridor Designations:** San Francisco municipal commercial corridor boundaries (e.g., Central Market, Mission Street, Chinatown).
* **SBA 7(a) Lending & Charge-Offs:** FOIA published loan records from the Small Business Administration, indicating historical financial distress and actual business failure.
* **Neighborhood Demographics:** Census American Community Survey (ACS) 5-year estimates for poverty rates, median household income, and zero-vehicle households.

### 2. Modeled Relationships
* **Supply Intensity (`Supplies`):** Bureau of Economic Analysis (BEA) Input-Output Make-Use direct requirements tables. Federal benchmarks determine the average purchase rate between industry pairs; geographic proximity models the specific business-to-business pairing.
* **Workforce Footfall (`DrawsFootfall`):** Census LEHD worker counts by block allocated across proximal retail establishments.

---

## Decision Heuristics

1. **Distress != Centrality != Priority:**
   * A business in deep distress is often an isolated leaf node. Saving it preserves exactly 1 storefront.
   * Intermediary hubs with moderate distress (e.g. building supply, wholesale food) carry high network multipliers. Saving them protects clusters of dependent contractors, delis, and cafes.
2. **Fragility Multiplier:**
   * Downstream businesses with prior SBA loan charge-offs or restructuring have zero buffer for supply disruptions. When an applicant protects fragile downstream businesses, its priority score is amplified.
3. **Upstream Veto:**
   * If an applicant's primary suppliers (>40% input share) are distressed or failing, relief cannot restore solvency and is vetoed or flagged.
4. **Reserve Allocation:**
   * The advisor reserves 20–30% of total funds for contingency shocks rather than over-allocating on marginal leaves.
