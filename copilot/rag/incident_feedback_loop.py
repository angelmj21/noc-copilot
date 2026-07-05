"""
Issue #24 — Continuous RAG learning loop.
After an incident is marked resolved (data/incidents/), auto-generate a short
summary (timestamp, root cause, fix applied) and ingest it into the vector
store via ingest_docs.py, so future retrievals include it.
Known limitation: a wrong/incomplete summary can reinforce itself on reuse —
document this as a stated limitation, not something to silently guard against.
"""
