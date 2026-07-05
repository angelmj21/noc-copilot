# Build issues — pick one at a time

30 issues, ordered so each only depends on issues above it within the same
or an earlier milestone. Copy each into a GitHub Issue (title + body).
Innovations from the base PS are marked [INNOVATION].

---

## Milestone 1 — Simulated network (Objective 1)

**#1 — Set up Containerlab topology**
Install Containerlab + an FRR container image. Get `network_sim/topology/branch_hub_dc.clab.yml`
deploying successfully with 4 nodes reachable from each other.
Acceptance: `clab inspect` shows all nodes up, you can ping across the topology.

**#2 — Generate synthetic background traffic**
Implement `network_sim/traffic_gen/generate_traffic.py` using scapy.
Acceptance: traffic visible via `tcpdump` on any node.

**#3 — Build fault injection scenarios**
At least 3 fault types in `network_sim/fault_injection/fault_scenarios.py`:
interface flap, gradual congestion buildup, BGP session drop. Log ground-truth
fault start/end timestamps to CSV.
Acceptance: each fault triggerable on demand, visible in routing/traffic behavior.

---

## Milestone 2 — Telemetry pipeline

**#4 — SNMP collector** — poll interface utilization/errors per node.
**#5 — Syslog collector** — capture BGP/OSPF adjacency changes, route flaps.
**#6 — Normalize telemetry** — merge into one aligned dataframe (timestamp, node, metric, value).
**#7 — Storage layer** — persist to SQLite or Parquet.

---

## Milestone 3 — Predictive engine (Objective 2)

**#8 — Feature engineering**
Rolling mean/std/slope over sliding windows. Label "pre-fault" if a fault
(from #3's log) occurs within your forecast horizon after the window.

**#9 — Baseline Prophet model**
One single-metric forecast end to end — proves pipeline plumbing before
adding complexity. Note: Prophet is not paired with SHAP (see #14).

**#10 — LightGBM classifier**
Main model on engineered features. Handle class imbalance with `scale_pos_weight`.

**#11 — (Optional/stretch) LSTM model**
Only attempt once #10 works and you want a deep learning comparison.

**#12 — Evaluation metrics**
Precision, recall, false-positive rate, lead time. Chronological split only.

**#13 — Inference wrapper**
Given a live telemetry window, output predicted issue type, confidence,
time-to-impact. Leaves a slot for the SHAP explanation object from #14.

**#14 — [INNOVATION] SHAP explainability module**
Depends on #10 (LightGBM) specifically — SHAP doesn't apply to Prophet's
univariate decomposition, so this pairs only with the gradient boosting path.
Use `shap.TreeExplainer` (fast, CPU-only). Output per-prediction top-N
contributing features with SHAP values, structured for direct use in the
copilot's prompt template (#19).
Acceptance: for any single prediction, you can print "this fired because
[metric X] rose Y% and [metric Z] crossed threshold W" grounded in real values.

---

## Milestone 4 — [INNOVATION] Topology graph & blast radius

Can be built in parallel with Milestones 2 to 3 — only needs the topology
config from #1, nothing else.

**#15 — Build topology graph**
`topology_graph/graph_builder.py` — parse `branch_hub_dc.clab.yml` into a
networkx graph. Nodes = devices, edges = links. Keep this module dependency-free
of workflow/ and copilot/ so both can import it cleanly.

**#16 — Centrality analysis**
`topology_graph/centrality.py` — compute betweenness centrality to identify
critical nodes/links. Same technique as the Route Resilience problem
statement, applied to network infrastructure instead of roads.

**#17 — Blast radius simulator**
`topology_graph/blast_radius.py` — given a node/link to "remove," recompute
shortest paths and return which nodes lose connectivity or take a longer
route, plus a severity score. This is the core of the what-if innovation.
Acceptance: removing the hub node should show a larger blast radius than
removing a single branch link — sanity-check the numbers make physical sense.

---

## Milestone 5 — Offline LLM copilot (Objective 3)

**#18 — Load a quantized offline LLM**
Phi-3-mini or Llama 3.2 3B (GGUF) via llama-cpp-python or Ollama. Verify
zero outbound network calls during inference (check with a network monitor
while running) — this is your air-gap proof, worth a screenshot for your writeup.

**#19 — Prompt templates**
Must incorporate: SHAP values (#14), blast radius context (#17), and
retrieved runbook context (#22). Instruct the model explicitly to ground
its explanation in these numbers, not invent reasoning.

**#20 — RAG ingestion**
Write realistic fake runbooks + past-incident summaries into
`data/runbooks/` and `data/incidents/`. Embed with sentence-transformers.

**#21 — Vector store** — ChromaDB wrapper (add, query).

**#22 — Retriever** — given a prediction, retrieve top-k relevant chunks.

**#23 — Responder**
Tie #13+#14 (prediction + SHAP) + #17 (blast radius) + #22 (retrieved
context) + #19 (prompt) into one function returning an operator-ready
natural language explanation.

**#24 — [INNOVATION] Continuous RAG feedback loop**
After an incident in `data/incidents/` is marked resolved, auto-generate a
short summary (timestamp, root cause, fix applied) and ingest it via #20's
pipeline so future retrievals include it.
Known limitation, document don't fix: a wrong or incomplete summary can
reinforce itself on reuse. State this explicitly in your writeup as a
limitation and future-work item.

---

## Milestone 6 — Workflow automation (Objective 4)

**#25 — Event correlation**
Use the shared topology graph (#15) to group simultaneous alerts likely
caused by the same root event.

**#26 — Alert prioritization**
Rank by confidence score AND blast-radius severity (#17) — a high-confidence
prediction on a low-impact edge node should rank below a medium-confidence
prediction on a hub with a large blast radius.

**#27 — Playbook matcher**
Map predicted issue type to a documented runbook procedure in `data/runbooks/`.

---

## Milestone 7 — Dashboard (ties everything together)

**#28 — Streamlit dashboard core**
Live telemetry plots, alert feed sorted by priority (#26).

**#29 — [INNOVATION] What-if blast radius panel**
Operator clicks a node/link in a topology view; call `blast_radius.py` (#17)
live and render affected downstream nodes + severity, before any real
failure happens.

**#30 — Copilot explanation panel**
Click any alert to see the copilot's explanation (#23) plus matched playbook (#27).

---

## Suggested order of attack

Milestone 1 first, always — nothing downstream has real data without it.
Milestone 4 (topology graph, blast radius) can run in parallel with
Milestones 2 to 3 the moment #1 is done, since it only needs the topology
config, not live telemetry. Milestone 5's LLM loading (#18) is also
independently startable early with mock prediction data, if you want a
quick standalone win before the networking pieces are ready.
