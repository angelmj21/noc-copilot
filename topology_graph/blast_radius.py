"""
Issue #17 — Blast radius simulator.
Given a node/link to "remove," compute which downstream nodes lose
connectivity or take a longer path, using networkx shortest-path recalculation
before/after removal. Returns an affected-node list + severity score.
This is the core of the "what-if" innovation — feeds both the dashboard
panel and alert_prioritization.py's impact scoring.
"""
