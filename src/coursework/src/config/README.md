# Configuration

Declarative YAML read by `coursework_cv.infrastructure.settings.load_settings`. No imports, no
business logic, no credentials, no absolute machine paths.

## Files

| File | Responsibility | Owner decision |
|---|---|---|
| `paths.yaml` | Root-relative path conventions and layer/artifact kinds. | none (foundation) |
| `datasets.yaml` | Dataset sources, versions, licenses, group strategies. | CONFIRM 01 |
| `split.yaml` | 80:20 outer, 80:20 inner, seed, group strategy, deviation policy. | CONFIRM 03 |
| `processing.yaml` | Ignore ID, depth divisor, depth range, transform policy. | CONFIRM 02 |
| `models.yaml` | Model registry: task, provider, revision, output kind. | CONFIRM 04, 05 |
| `experiments.yaml` | Strategies, experiment IDs, seeds, selection metrics. | CONFIRM 06, 09 |
| `evaluation.yaml` | Metrics, protocols, invalid-prediction policy, latency. | CONFIRM 08 |
| `demo.yaml` | Fusion/class statistics and demo output settings. | CONFIRM 07, 10 |

## Status of values

Values recorded in these files (`outer_train_ratio: 0.8`, `seed: 42`, `ignore_id: 255`,
`depth_decode_divisor: 256`, `max_gt_depth_m: 80.0`, ...) are **proposed by the plan**, not
owner confirmations. `decision_status: pending` marks this. Writing a value into YAML never
approves it.

## Validation

`load_settings` validates:

1. every file exists and is a non-empty YAML mapping;
2. required keys, types, enums and numeric ranges;
3. root-relative paths (absolute paths are rejected);
4. `decision_status` is `approved` or `pending`.

Two levels are distinct:

- **Foundation validation** (always runs) loads and reports pending parameters.
- **Stage execution guard** (`Settings.require_decision`) raises `ConfigError` when a stage
  requires a decision that is still pending.

The effective configuration digest (SHA-256 of all resolved values) is exposed by
`python -m coursework_cv config`.
