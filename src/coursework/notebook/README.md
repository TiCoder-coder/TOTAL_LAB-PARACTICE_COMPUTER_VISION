# Notebook

`notebook_coursework.ipynb` is a **read-only presentation facade**. All logic lives in
`coursework_cv`; cells only call `NotebookSession` methods and render results.

## Rules

- Default session is `build_session(root)` → `read_only`.
- Run All must never download data, load weights, train, run inference or execute the final test.
- Heavy stages run only through an approved session (`execution_mode="approved"` + approval ID)
  and are not part of Run All.
- No `sys.path.append`, no hard-coded absolute paths in the package (the notebook may set its own
  root explicitly), no duplicated algorithms.
- Missing artifacts display explicit `NOT_RUN`/`BLOCKED` status, never fabricated charts.
- Committed notebooks carry no outputs.

## Kernel

The notebook declares `kernelspec: python3`. No new kernel was registered at WP01.

## Tests

```bash
python -m pytest notebook/__tests__ -q
```

- `test_notebook_contract.py` checks format, imports, no committed outputs and no heavy calls.
- `test_notebook_smoke.py` executes an in-memory copy (root cell rewritten to this checkout) via
  `nbclient`, without network or heavy stages. The original notebook is never modified.
