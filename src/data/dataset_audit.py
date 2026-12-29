from pathlib import Path
import hashlib
import platform
import sys

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "challenge-2012"
SET_A = RAW / "set-a"
REPORT = ROOT / "reports" / "dataset_audit"

VITALS = ["HR", "RespRate", "SysABP", "DiasABP", "MAP", "SaO2", "Temp"]


def parse_time(value: str) -> float:
    hour, minute = value.split(":")
    return int(hour) + int(minute) / 60


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    REPORT.mkdir(parents=True, exist_ok=True)
    outcomes_path = RAW / "Outcomes-a.txt"
    if not outcomes_path.exists():
        raise FileNotFoundError(
            f"Missing {outcomes_path}. Run: python src/data/download_challenge2012.py"
        )
    outcomes = pd.read_csv(outcomes_path)
    files = sorted(path for path in SET_A.rglob("*.txt") if path.name != "Outcomes-a.txt")
    if not files:
        raise FileNotFoundError(
            f"Missing Set A data under {SET_A}. Run: python src/data/download_challenge2012.py"
        )

    overview_rows = []
    missing_rows = []
    mech_rows = []
    error_rows = []

    for path in files:
        record_id = int(path.stem)
        try:
            frame = pd.read_csv(path)
            frame = frame.assign(_hour=frame["Time"].map(parse_time))
            observed = set(frame["Parameter"].tolist())
            duration = frame["_hour"].max() if len(frame) else None

            overview_rows.append({
                "RecordID": record_id,
                "row_count": len(frame),
                "duration_hours": duration,
                "has_24_hours": duration is not None and duration >= 24,
                "has_48_hours": duration is not None and duration >= 48,
            })

            counts = frame["Parameter"].value_counts()
            for parameter in VITALS:
                missing_rows.append({
                    "RecordID": record_id,
                    "Parameter": parameter,
                    "observed_rows": int(counts.get(parameter, 0)),
                    "missing": parameter not in observed,
                })

            mech = frame.loc[frame["Parameter"] == "MechVent", ["_hour", "Value"]].copy()
            values = mech["Value"].tolist()
            unique = sorted(set(values))
            transition_0_to_1 = sum(a == 0 and b == 1 for a, b in zip(values, values[1:]))
            transition_1_to_0 = sum(a == 1 and b == 0 for a, b in zip(values, values[1:]))

            mech_rows.append({
                "RecordID": record_id,
                "observed_rows": len(mech),
                "unique_values": ";".join(str(v) for v in unique),
                "first_observed_hour": mech["_hour"].min() if len(mech) else None,
                "last_observed_hour": mech["_hour"].max() if len(mech) else None,
                "first_observed_value": values[0] if values else None,
                "observed_0_to_1_transitions": transition_0_to_1,
                "observed_1_to_0_transitions": transition_1_to_0,
                "has_timestamped_1": int(any(v == 1 for v in values)),
                "has_unclear_missing_pre_mech": int(not len(mech) or not (len(mech) and mech["_hour"].min() <= 24 and values[0] == 0)),
            })
        except Exception as exc:
            error_rows.append({"RecordID": record_id, "error": str(exc)})

    overview = pd.DataFrame(overview_rows)
    missing = pd.DataFrame(missing_rows)
    mechvent = pd.DataFrame(mech_rows)

    overview.to_csv(REPORT / "dataset_overview.csv", index=False)
    missing.to_csv(REPORT / "missingness.csv", index=False)
    mechvent.to_csv(REPORT / "mechvent_audit.csv", index=False)
    pd.DataFrame(error_rows).to_csv(REPORT / "dataset_errors.csv", index=False)

    missing_summary = missing.groupby("Parameter").agg(
        record_count=("RecordID", "count"),
        records_with_observation=("observed_rows", lambda s: int((s > 0).sum())),
        total_observed_rows=("observed_rows", "sum"),
    ).reset_index()
    missing_summary["missing_record_count"] = missing_summary["record_count"] - missing_summary["records_with_observation"]
    missing_summary.to_csv(REPORT / "missingness_summary.csv", index=False)

    set_a_zip = RAW / "set-a.zip"
    official_intro = REPORT / "challenge2012_intro.pdf"
    unique_mech_values = set(
        value
        for values in mechvent["unique_values"].dropna()
        for value in str(values).split(";")
        if value
    )
    gate = (
        len(error_rows) == 0
        and unique_mech_values == {"1.0"}
        and int(mechvent["observed_0_to_1_transitions"].sum()) > 0
    )

    lines = [
        "# Dataset Audit - PhysioNet/CinC Challenge 2012",
        "",
        f"- Audit time: 2026-12-29",
        f"- Python: {platform.python_version()}",
        f"- Set A files: {len(files)}",
        f"- Outcome rows: {len(outcomes)}",
        f"- Set A ZIP SHA-256: `{file_hash(set_a_zip) if set_a_zip.exists() else 'NOT_AVAILABLE'}`",
        f"- Official introduction PDF SHA-256: `{file_hash(official_intro) if official_intro.exists() else 'NOT_DOWNLOADED'}`",
        f"- Parse errors: {len(error_rows)}",
        "",
        "## Data coverage",
        f"- RecordIDs with at least 24 hours: {int(overview['has_24_hours'].sum())}",
        f"- RecordIDs with at least 48 hours: {int(overview['has_48_hours'].sum())}",
        "",
        "## MechVent",
        f"- Records with at least one MechVent observation: {int(mechvent['observed_rows'].gt(0).sum())}",
        f"- Records with at least one timestamped value 1: {int(mechvent['has_timestamped_1'].sum())}",
        f"- Observed 0 to 1 transitions: {int(mechvent['observed_0_to_1_transitions'].sum())}",
        f"- Observed 1 to 0 transitions: {int(mechvent['observed_1_to_0_transitions'].sum())}",
        "",
        "## GATE 1 preliminary result",
        f"- Automated structural check: `{'PASS' if gate else 'FAIL'}`",
        "- GATE 1 must not be closed until official variable encoding and the timestamp reliability of MechVent are verified.",
        "- Missing MechVent rows are not interpreted as value 0.",
        "",
        "## Outputs",
        "- `dataset_overview.csv`",
        "- `missingness.csv`",
        "- `missingness_summary.csv`",
        "- `mechvent_audit.csv`",
        "- `dataset_errors.csv`",
        "",
    ]
    (REPORT / "dataset_audit.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"Audited {len(files)} records")
    print(f"Parse errors: {len(error_rows)}")
    print(f"24-hour records: {int(overview['has_24_hours'].sum())}")
    print(f"Observed MechVent 0->1 transitions: {int(mechvent['observed_0_to_1_transitions'].sum())}")


if __name__ == "__main__":
    main()
