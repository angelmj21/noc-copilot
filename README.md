# Air-Gapped Predictive NOC Copilot

Solo learning project based on ISRO BAH 2026 PS#13. Fully offline / air-gapped
predictive fault detection + LLM copilot for SD-WAN/MPLS networks. CPU-only build.

## Modules
- `network_sim/` — simulated topology, traffic, fault injection (Containerlab)
- `telemetry/` — collectors + pipeline that normalize raw network signals
- `predictive_engine/` — feature engineering, forecasting models, SHAP explainability
- `topology_graph/` — graph builder, centrality, blast-radius what-if simulator
- `copilot/` — offline LLM + local RAG + continuous incident feedback loop
- `workflow/` — event correlation, alert prioritization, playbook matching
- `dashboard/` — Streamlit operator UI, incl. what-if panel
- `data/` — runbooks, past incidents, raw telemetry (all local, air-gapped)

Three innovations beyond the base problem statement: blast-radius what-if
simulation (`topology_graph/`), SHAP-grounded copilot explanations
(`predictive_engine/explainability/`), and a continuous RAG feedback loop
(`copilot/rag/incident_feedback_loop.py`).

See `docs/architecture.md` for the full pipeline diagram and `docs/issues.md`
for the ordered 30-issue build plan (mirrors GitHub issues).

## Setup
```
pip install -r requirements.txt
```
No GPU required. All models chosen to run acceptably on CPU.
