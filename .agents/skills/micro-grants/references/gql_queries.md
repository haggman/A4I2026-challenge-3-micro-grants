# BigQuery Property Graph Traversal (GQL) Reference

This reference documents the GQL traversal patterns used by CivicGraph Advisor to evaluate commercial corridor resilience under BigQuery Property Graphs.

---

## 1. Downstream Cascade Traversal (`Supplies` & `DrawsFootfall`)

Follows directed edges forward from the applicant seed node to identify downstream businesses that suffer loss of supply or worker footfall if the seed business closes.

```sql
GRAPH `a4i_econ.corridor_graph`
MATCH p = (seed:Business {id: @seed_id})-[:Supplies|DrawsFootfall]->{1, 3}(exposed:Business)
RETURN 
    seed.name AS seed_name,
    exposed.id AS exposed_id,
    exposed.name AS exposed_name,
    exposed.naics_industry AS industry,
    PATH_LENGTH(p) AS hop_distance,
    EXISTS((exposed)-[:BorrowedFrom]->(b:Bank) WHERE b.charge_off = true) AS is_fragile
ORDER BY hop_distance ASC
```

### Quantifier Explanation:
- `->{1, 3}`: Matches paths of 1, 2, or 3 hops downstream. SQL requires explicit JOIN rewriting per hop; GQL treats variable-depth traversal as a native property.

---

## 2. Upstream Vendor Viability (`<-[:Supplies]-`)

Follows directed edges **backward** from the applicant to audit the health and stability of the applicant's suppliers.

```sql
GRAPH `a4i_econ.corridor_graph`
MATCH (vendor:Business)-[:Supplies]->(applicant:Business {id: @applicant_id})
OPTIONAL MATCH (vendor)-[:BorrowedFrom]->(bank:Bank)
RETURN 
    vendor.id AS vendor_id,
    vendor.name AS vendor_name,
    vendor.naics_industry AS vendor_industry,
    bank.bank_name AS lender,
    bank.charge_off AS has_charged_off
```

### Strategic Purpose:
Prevents sinking municipal grant capital into a business whose primary supplier is already failing. If the supplier is collapsing, direct cash relief to the buyer will not prevent insolvency.

---

## 3. Anchor Closure Compound Traversal (Forward then Backward)

For an anchor employer or workplace block departure:
1. Walk **forward** along `DrawsFootfall` to find patronized retail/hospitality shops.
2. Walk **backward** along `<-[:Supplies]-` from those shops to identify upstream local producers and roasters that lose their customer base without ever being located near the anchor.

```sql
GRAPH `a4i_econ.corridor_graph`
MATCH (anchor:Employer {id: @anchor_id})-[:DrawsFootfall]->(retail:Business)<-[:Supplies]-(producer:Business)
RETURN 
    anchor.block_id,
    retail.name AS retail_store,
    producer.name AS hidden_exposed_producer
```
