"""
Issue #26 — Rank open alerts by confidence score AND blast-radius severity
(from topology_graph/blast_radius.py), not confidence alone. A high-confidence
prediction on a low-impact edge node should rank below a medium-confidence
prediction on a hub with a large blast radius.
"""
