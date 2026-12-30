"""Run a synthetic-only model smoke test; this is not clinical evidence."""

from __future__ import annotations

import argparse
import math
import random
from collections.abc import Sequence

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


VITALS = ("HR", "RespRate", "MAP", "SaO2", "Temp")
TARGET = "demo_target"


def generate_synthetic_observations(
    n_patients: int = 400,
    n_hours: int = 24,
    seed: int = 42,
) -> pd.DataFrame:
    if n_patients < 20:
        raise ValueError("n_patients must be at least 20 for a stratified smoke test")
    if n_hours < 2:
        raise ValueError("n_hours must be at least 2 to calculate temporal features")

    rng = random.Random(seed)
    rows = []
    for patient_index in range(n_patients):
        positive = patient_index % 2 == 0
        risk = rng.uniform(0.2, 1.0) * (1 if positive else -1)
        baseline = {
            "HR": rng.gauss(76, 8),
            "RespRate": rng.gauss(17, 2),
            "MAP": rng.gauss(88, 7),
            "SaO2": rng.gauss(97, 1),
            "Temp": rng.gauss(36.8, 0.3),
        }
        slopes = {
            "HR": 0.02 + 0.45 * risk,
            "RespRate": 0.01 + 0.12 * risk,
            "MAP": -0.02 - 0.28 * risk,
            "SaO2": -0.005 - 0.06 * risk,
            "Temp": 0.001 + 0.018 * risk,
        }

        for hour in range(n_hours):
            row = {
                "patient_id": f"SYNTHETIC_{patient_index:04d}",
                "hour": hour,
                TARGET: int(positive),
            }
            for vital in VITALS:
                row[vital] = baseline[vital] + slopes[vital] * hour + rng.gauss(0, 0.35)
            rows.append(row)

    return pd.DataFrame(rows)


def build_patient_features(observations: pd.DataFrame) -> pd.DataFrame:
    required = {"patient_id", "hour", *VITALS}
    missing = required.difference(observations.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    if observations.empty:
        raise ValueError("observations must not be empty")
    if observations[list(VITALS)].isna().any().any():
        raise ValueError("synthetic MVP observations must not contain missing vital values")

    feature_rows = []
    for patient_id, patient in observations.groupby("patient_id", sort=True):
        patient = patient.sort_values("hour")
        hours = patient["hour"].astype(float).tolist()
        if len(set(hours)) != len(hours):
            raise ValueError(f"Duplicate observation hour for {patient_id}")

        mean_hour = sum(hours) / len(hours)
        hour_variance = sum((hour - mean_hour) ** 2 for hour in hours)
        row = {"patient_id": patient_id}
        for vital in VITALS:
            values = patient[vital].astype(float).tolist()
            mean_value = sum(values) / len(values)
            variance = sum((value - mean_value) ** 2 for value in values) / len(values)
            covariance = sum(
                (hour - mean_hour) * (value - mean_value)
                for hour, value in zip(hours, values)
            )
            row[f"{vital}_mean"] = mean_value
            row[f"{vital}_std"] = math.sqrt(variance)
            row[f"{vital}_first"] = values[0]
            row[f"{vital}_last"] = values[-1]
            row[f"{vital}_slope_per_hour"] = (
                covariance / hour_variance if hour_variance else 0.0
            )
        feature_rows.append(row)

    return pd.DataFrame(feature_rows).set_index("patient_id")


def run_smoke_test(
    n_patients: int = 400,
    n_hours: int = 24,
    seed: int = 42,
) -> tuple[int, int]:
    observations = generate_synthetic_observations(n_patients, n_hours, seed)
    target_counts = observations.groupby("patient_id")[TARGET].nunique()
    if not target_counts.eq(1).all():
        raise ValueError(f"{TARGET} must be constant within each synthetic patient")

    features = build_patient_features(observations)
    labels = observations.groupby("patient_id", sort=True)[TARGET].first()
    labels = labels.reindex(features.index)
    if labels.value_counts().min() < 2:
        raise ValueError("both synthetic target classes need at least two patients")

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.25,
        random_state=seed,
        stratify=labels,
    )
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=seed),
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    if len(predictions) != len(y_test):
        raise RuntimeError("model prediction count does not match the synthetic test split")

    return len(x_train), len(x_test)


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Run a synthetic-only MVP smoke test (not clinical evidence)."
    )
    parser.add_argument("--patients", type=int, default=400)
    parser.add_argument("--hours", type=int, default=24)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    train_count, test_count = run_smoke_test(args.patients, args.hours, args.seed)
    print("SYNTHETIC DATA ONLY: software smoke test; not clinical evidence.")
    print(f"Generated synthetic patients: {args.patients}; hours per patient: {args.hours}")
    print(f"Target: {TARGET}; model: standardized Logistic Regression")
    print(f"Patient-level split: {train_count} train, {test_count} test")
    print(f"Pipeline smoke test: PASS; produced {test_count} synthetic predictions.")
    print("No clinical performance metrics were calculated.")


if __name__ == "__main__":
    main()
