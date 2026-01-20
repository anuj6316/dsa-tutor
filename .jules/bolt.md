# Bolt's Journal

## 2024-05-22 - [Notebook Optimization]
**Learning:** Jupyter notebooks stored as JSON can be tricky to modify with line-based tools. Always parse as JSON to modify code cells safely.
**Action:** Use Python `json` module to load, modify, and dump notebooks with `ensure_ascii=False`.
