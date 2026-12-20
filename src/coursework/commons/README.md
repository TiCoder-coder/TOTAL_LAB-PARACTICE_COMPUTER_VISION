# Commons

Shared, static resources used by the package and the tests. This is **not** a Python package:
nothing here is imported as `commons`.

## Contents

| Path | Purpose |
|---|---|
| `schemas/manifest.schema.json` | Data artifact manifest (identity, files, hashes, provenance). |
| `schemas/run_manifest.schema.json` | Stage/run manifest with lifecycle status and approval fields. |
| `schemas/metrics.schema.json` | Task metrics; absent values are `null`, never fabricated zeros. |
| `templates/report.css` | Shared report styles; no remote CSS. |
| `templates/report.html.j2` | Jinja2 report template rendered with autoescaping. |
| `__tests__/test_schemas.py` | Positive and negative schema validation. |

## Contracts

- Every schema declares a `schema_version` field with a `MAJOR.MINOR.PATCH` pattern.
- Manifests cannot represent a `SUCCESS` run that carries an `error_code`.
- File references must be POSIX relative paths: no absolute paths, no `..`, no backslashes.
- Hashes are lowercase hex SHA-256.
- Templates escape user content; missing metrics render as `NOT_RUN`.

Schema changes are versioned; bumping a schema requires updating the consuming tests.
