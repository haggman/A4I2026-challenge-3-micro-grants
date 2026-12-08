#!/usr/bin/env python3
"""
CLI entry point for running the CivicGraph Advisor evaluation skill.
Supports direct CLI invocation from Antigravity agents or human team members.
"""

import sys
import os
import argparse
import json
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

from agent.agent import CivicGraphAdvisorAgent
from agent.tools.graph_tools import trace_downstream_cascade, check_upstream_vendors
from agent.tools.resilience_tools import audit_demographic_equity, optimize_grant_portfolio

def main():
    parser = argparse.ArgumentParser(
        description="CivicGraph Advisor: Economic Resilience Evaluation CLI for Antigravity"
    )
    parser.add_argument(
        "--budget",
        type=float,
        default=50000.0,
        help="Total emergency grant relief budget (default: $50,000.00)"
    )
    parser.add_argument(
        "--candidates",
        type=str,
        default="biz_hw_01,biz_gift_02,biz_bakery_03",
        help="Comma-separated business candidate IDs or path to a JSON list file"
    )
    parser.add_argument(
        "--corridor",
        type=str,
        default="central-market",
        help="Commercial corridor name (default: central-market)"
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Optional file path to write output memo or JSON"
    )
    parser.add_argument(
        "--json-only",
        action="store_true",
        help="Output raw structured evaluation data as JSON instead of Markdown Memo"
    )

    args = parser.parse_args()

    # Parse candidates
    if os.path.isfile(args.candidates):
        with open(args.candidates, "r", encoding="utf-8") as f:
            candidate_list = json.load(f)
            if isinstance(candidate_list, dict) and "candidates" in candidate_list:
                candidate_list = candidate_list["candidates"]
    else:
        candidate_list = [c.strip() for c in args.candidates.split(",") if c.strip()]

    print(f"🚀 Running CivicGraph Advisor for Corridor: {args.corridor}")
    print(f"💼 Budget: ${args.budget:,.2f} | Candidates: {', '.join(candidate_list)}")
    print("━" * 60)

    if args.json_only:
        evaluations = []
        for cid in candidate_list:
            downstream = trace_downstream_cascade(cid, max_hops=3)
            upstream = check_upstream_vendors(cid)
            evaluations.append({
                "candidate_id": cid,
                "name": downstream.get("name"),
                "industry": downstream.get("industry"),
                "requested_amount": downstream.get("requested_amount", 15000),
                "cascade": downstream.get("cascade", []),
                "upstream_vendors": upstream.get("vendors", [])
            })
        portfolio = optimize_grant_portfolio(args.budget, evaluations)
        equity = audit_demographic_equity(["06075012502", "06075017802"])
        
        result_payload = {
            "corridor": args.corridor,
            "budget": args.budget,
            "candidate_ids": candidate_list,
            "portfolio": portfolio,
            "equity_audit": equity,
            "evaluations": evaluations
        }
        output_text = json.dumps(result_payload, indent=2)
    else:
        agent = CivicGraphAdvisorAgent()
        output_text = agent.evaluate_corridor_applicants(
            budget=args.budget,
            candidate_ids=candidate_list
        )

    print(output_text)

    if args.output:
        out_path = Path(args.output).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(output_text)
        print(f"\n✅ Result saved to: {out_path}")

if __name__ == "__main__":
    main()
