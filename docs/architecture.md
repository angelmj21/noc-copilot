# Architecture

```
network_sim  --generates-->  telemetry  --features-->  predictive_engine
    |                                                        |
    | (topology config)                              predictions + SHAP (explainability/)
    v                                                        |
topology_graph                                               |
  graph_builder -> centrality -> blast_radius                |
    |                        |                                |
    |  (impact score)        |  (what-if)                     |
    v                        v                                v
workflow/alerting      dashboard/whatif_panel        copilot/responder
    |                                                          ^
    v                                                          |
workflow/correlation, playbooks                    copilot/rag (+ feedback_loop)
    |                                                          ^
    v                                                          |
             dashboard  <-------------------------  data/runbooks, incidents
```

Everything runs locally, CPU-only. No component makes an outbound network
call at runtime — this is the air-gap requirement from the problem
statement. Worth explicitly testing: block outbound traffic at the OS
firewall level while running the full pipeline and confirm nothing breaks.

Three innovations layered on top of the base problem statement:
1. `topology_graph/blast_radius.py` — what-if failure simulation using
   graph centrality, surfaced live in the dashboard.
2. `predictive_engine/explainability/shap_explainer.py` — grounds the
   copilot's natural-language explanations in real feature attributions
   rather than free-form LLM reasoning.
3. `copilot/rag/incident_feedback_loop.py` — resolved incidents
   automatically become future RAG context, no retraining needed.

See docs/issues.md for the ordered 30-issue build plan.
