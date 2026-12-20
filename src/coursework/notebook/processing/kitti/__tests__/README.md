# Notebook Tests

- `test_notebook_contract.py` — structure, public imports only, read-only default, no committed outputs, kernel metadata.
- `test_notebook_smoke.py` — executes an in-memory copy with `nbclient` (no network, no heavy stages).

Run: `python -m pytest notebook/__tests__ -q`
