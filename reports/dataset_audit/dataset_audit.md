# Dataset Audit - PhysioNet/CinC Challenge 2012

- Audit time: 2026-12-29
- Python: 3.12.10
- Set A files: 4000
- Outcome rows: 4000
- Set A ZIP SHA-256: `1433638192fda622e8bb11a4559b8af2dbb1c69f0e1c3b5b606cc12aabd0a4c5`
- Official introduction PDF SHA-256: `18cf390d1ec19abf90cf396de66c280f0ac2d427499f454ac885b22d3e5be37b`
- Parse errors: 0

## Data coverage
- RecordIDs with at least 24 hours: 3989
- RecordIDs with at least 48 hours: 76

## MechVent
- Records with at least one MechVent observation: 2529
- Records with at least one timestamped value 1: 2529
- Observed 0 to 1 transitions: 0
- Observed 1 to 0 transitions: 0

## GATE 1 preliminary result
- Automated structural check: `FAIL`
- GATE 1 must not be closed until official variable encoding and the timestamp reliability of MechVent are verified.
- Missing MechVent rows are not interpreted as value 0.

## Outputs
- `dataset_overview.csv`
- `missingness.csv`
- `missingness_summary.csv`
- `mechvent_audit.csv`
- `dataset_errors.csv`
