"""
Issue #8 — Feature engineering.
Rolling mean/std/slope of utilization, latency, error counters over sliding
windows. Label a window "pre-fault" if a fault (from fault_scenarios.py log)
occurs within the forecast horizon after that window.
"""
