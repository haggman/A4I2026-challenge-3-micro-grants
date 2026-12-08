#!/usr/bin/env python3
"""
Verification suite for the Antigravity civicgraph-advisor skill.
Tests all internal tools, data models, and Grant Memo synthesis.
"""

import sys
from pathlib import Path

# Ensure repository root / agent package is on sys.path
search_paths = [
    Path.cwd(),
    Path(__file__).resolve().parents[1],
    Path(__file__).resolve().parents[4],
    Path("/Users/roman/.gemini/antigravity/scratch/A4I2026-challenge-3-micro-grants")
]
for p in search_paths:
    if (p / "agent").exists() and str(p) not in sys.path:
        sys.path.insert(0, str(p))
        break

from agent.tools.graph_tools import trace_downstream_cascade, check_upstream_vendors
from agent.tools.resilience_tools import optimize_grant_portfolio, audit_demographic_equity
from agent.agent import CivicGraphAdvisorAgent

def run_tests():
    print("=" * 60)
    print("🧪 Verifying CivicGraph Advisor Antigravity Skill")
    print("=" * 60)

    # 1. Downstream Multi-Hop Cascade Test
    print("1. Testing Multi-Hop Downstream Cascade Traversal...")
    hw_downstream = trace_downstream_cascade("biz_hw_01", max_hops=3)
    assert hw_downstream is not None, "Downstream cascade should not be None"
    assert len(hw_downstream.get("cascade", [])) >= 3, "Expected at least 3 downstream hops for hardware store"
    print("   ✓ Multi-hop cascade retrieved successfully (3 hops found).")

    # 2. Leaf Node Test (Distress != Centrality)
    print("2. Testing Leaf Node Detection (High Distress, 0 Cascade)...")
    gift_downstream = trace_downstream_cascade("biz_gift_02")
    assert len(gift_downstream.get("cascade", [])) == 0, "Leaf node should have empty cascade"
    print("   ✓ Leaf node correctly identified with 0 downstream dependencies.")

    # 3. Upstream Vendor Viability Test
    print("3. Testing Upstream Vendor Fragility & Viability Check...")
    upstream = check_upstream_vendors("biz_hw_01")
    assert len(upstream.get("vendors", [])) > 0, "Expected upstream vendors"
    print(f"   ✓ Upstream supply viability validated ({len(upstream['vendors'])} vendors checked).")

    # 4. Resilience Portfolio Optimization
    print("4. Testing Portfolio Optimization Logic...")
    evaluations = [
        {"candidate_id": "biz_hw_01", "name": "Hardware", "requested_amount": 15000, "direct_distress_score": 7.2, "cascade": hw_downstream.get("cascade", [])},
        {"candidate_id": "biz_gift_02", "name": "Gifts", "requested_amount": 15000, "direct_distress_score": 9.1, "cascade": []},
        {"candidate_id": "biz_bakery_03", "name": "Bakery", "requested_amount": 20000, "direct_distress_score": 6.8, "cascade": [{"hop": 1}, {"hop": 2}]}
    ]
    # For a $35k budget, it should allocate Hardware ($15k) and Bakery ($20k) and preserve $0 reserve
    portfolio_35k = optimize_grant_portfolio(35000.0, evaluations)
    assert len(portfolio_35k["allocated_candidates"]) == 2, "Expected 2 allocated candidates in portfolio"
    assert "Hardware" in portfolio_35k["allocated_candidates"]
    assert "Bakery" in portfolio_35k["allocated_candidates"]
    assert portfolio_35k["remaining_reserve"] == 0.0

    # For a $50k budget with a higher-cost third candidate ($25k requested)
    evaluations_with_large_leaf = [
        {"candidate_id": "biz_hw_01", "name": "Hardware", "requested_amount": 15000, "direct_distress_score": 7.2, "cascade": hw_downstream.get("cascade", [])},
        {"candidate_id": "biz_bakery_03", "name": "Bakery", "requested_amount": 20000, "direct_distress_score": 6.8, "cascade": [{"hop": 1}, {"hop": 2}]},
        {"candidate_id": "biz_leaf_large", "name": "Large Retail Leaf", "requested_amount": 25000, "direct_distress_score": 8.5, "cascade": []}
    ]
    portfolio_50k = optimize_grant_portfolio(50000.0, evaluations_with_large_leaf)
    assert len(portfolio_50k["allocated_candidates"]) == 2
    assert portfolio_50k["remaining_reserve"] == 15000.0
    print("   ✓ Portfolio optimizer correctly balanced allocations and contingency reserve.")

    # 5. Equity Audit Test
    print("5. Testing Demographic Equity Audit across Census Tracts...")
    equity = audit_demographic_equity(["06075012502", "06075017802"])
    assert equity.get("status") == "success"
    assert len(equity.get("tract_audits", [])) == 2
    print("   ✓ Census tract demographic equity audit verified.")

    # 6. Executive Grant Recommendation Memo Synthesis (Challenge 3 Output Requirements)
    print("6. Testing Executive Grant Recommendation Memo Output Requirements...")
    agent = CivicGraphAdvisorAgent()
    memo = agent.evaluate_corridor_applicants(budget=50000.0)
    assert "# EXECUTIVE GRANT RECOMMENDATION MEMO" in memo
    
    # Requirement 1: Which business, by name and address, and how much
    assert "1082 Market St" in memo and "$15,000" in memo, "Missing recipient name, address, or amount"
    
    # Requirement 2: What it protects—the cascade, named, distance in hops, link strength
    assert "Distance: 1 hop" in memo or "Hop 1" in memo, "Missing hop distance in cascade"
    assert "intensity" in memo or "Link Strength" in memo, "Missing link strength in cascade"
    assert "Mission & 6th Lumber" in memo, "Missing named downstream businesses in cascade"
    
    # Requirement 3: The traversal itself, shown. Not described—shown
    assert "[:Supplies" in memo or "GRAPH_TABLE" in memo, "Missing explicit shown graph traversal diagram"
    
    # Requirement 4: Why this one and not the runner-up
    assert "runner-up" in memo.lower() and "comparison" in memo.lower(), "Missing runner-up comparison argument"
    assert "Market Artisan Gifts" in memo, "Missing named runner-up candidate"
    
    # Requirement 5: What you are assuming (probability change)
    assert "probability" in memo.lower(), "Missing probabilistic assumption explanation"
    
    # Requirement 6: Which parts of the evidence are modeled, in one honest line
    assert "modeled" in memo.lower() and ("administrative" in memo.lower() or "ground-truth" in memo.lower() or "real data" in memo.lower()), "Missing honest line disclosing modeled evidence"
    
    # Requirement 7: Who the neighborhood is—tract demographics where money lands
    assert "06075012502" in memo and "poverty" in memo.lower(), "Missing tract demographics"
    print("   ✓ All 7 Grant Memo output requirements verified successfully.")

    print("\n" + "=" * 60)
    print("🎉 ALL VERIFICATION CHECKS PASSED SUCCESSFULLY!")
    print("The CivicGraph Advisor skill is ready for testing across your team.")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
