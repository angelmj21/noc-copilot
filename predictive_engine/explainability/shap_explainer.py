"""
Issue #14 — SHAP explainability for the LightGBM model.
Pairs only with gradient_boost_model.py (SHAP doesn't apply to Prophet's
univariate decomposition). Use shap.TreeExplainer for speed on CPU.
Output: per-prediction top-N contributing features with their SHAP values,
in a format the copilot's prompt template can consume directly.
"""
