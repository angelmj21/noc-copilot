"""
Issue #15 — Build a networkx graph from the containerlab topology config
(network_sim/topology/branch_hub_dc.clab.yml). Nodes = devices, edges = links.
This graph is shared by workflow/ (correlation, alerting) and dashboard/
(what-if panel) — keep it dependency-free of both.
"""
