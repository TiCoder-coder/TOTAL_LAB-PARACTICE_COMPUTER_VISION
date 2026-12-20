# Commons Tests

`schema` tests for `../schemas/*.json`.

- Positive: one valid example per schema.
- Negative: missing required fields, invalid hashes, absolute/traversal paths,
  unknown enums, out-of-range metric values, and a `SUCCESS` run carrying an
  `error_code`.

Run: `python -m pytest commons/__tests__ -q`
