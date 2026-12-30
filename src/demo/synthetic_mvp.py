"""Run a synthetic-only model smoke test; this is not clinical evidence."""

from __future__ import annotations

import argparse
import json
import math
import random
from collections.abc import Sequence
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[2]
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
        risk = rng.gauss(0, 1)
        positive_probability = 1 / (1 + math.exp(-risk))
        positive = rng.random() < positive_probability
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
) -> dict[str, int | float]:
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
    positive_class_index = list(model.classes_).index(1)
    probabilities = model.predict_proba(x_test)[:, positive_class_index]

    return {
        "train_patients": len(x_train),
        "test_patients": len(x_test),
        "accuracy": float(accuracy_score(y_test, predictions)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "average_precision": float(average_precision_score(y_test, probabilities)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
    }


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Run a synthetic-only MVP smoke test (not clinical evidence)."
    )
    parser.add_argument("--patients", type=int, default=400)
    parser.add_argument("--hours", type=int, default=24)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "reports" / "synthetic_mvp" / "synthetic_demo_metrics.json",
    )
    args = parser.parse_args(argv)

    result = run_smoke_test(args.patients, args.hours, args.seed)
    metrics = {
        name: result[name]
        for name in ("accuracy", "roc_auc", "average_precision", "precision", "recall", "f1")
    }
    report = {
        "scope": "synthetic_only",
        "data": {
            "n_synthetic_subjects": args.patients,
            "hours_per_subject": args.hours,
            "seed": args.seed,
        },
        "generation": {
            "method": "hand-specified synthetic vital trends and a stochastic latent-risk label",
            "calibration": "not calibrated to Challenge 2012 or MIMIC-IV patient distributions",
        },
        "target": {
            "name": TARGET,
            "definition": (
                "stochastic label generated from a latent synthetic variable; "
                "not a clinical outcome"
            ),
        },
        "model": "StandardScaler + LogisticRegression",
        "split": {
            "method": "stratified subject-level split",
            "train_subjects": result["train_patients"],
            "test_subjects": result["test_patients"],
        },
        "metric_scope": "synthetic holdout only; not clinical model performance",
        "metrics": metrics,
        "interpretation": (
            "Software demonstration only. These metrics do not estimate clinical "
            "predictive performance, are not calibrated to patient data, and must "
            "not be presented as patient-data results."
        ),
    }
    output_path = args.output.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("SYNTHETIC DATA ONLY: metrics are not clinical evidence.")
    print(f"Generated synthetic subjects: {args.patients}; hours per subject: {args.hours}")
    print(f"Target: {TARGET}; model: standardized Logistic Regression")
    print(
        f"Subject-level split: {result['train_patients']} train, "
        f"{result['test_patients']} test"
    )
    print("Metrics on the synthetic holdout only:")
    for name, value in metrics.items():
        print(f"  {name}: {value:.3f}")
    print(f"Machine-readable output: {output_path}")
    print("Do not interpret these values as clinical performance.")


if __name__ == "__main__":
    main()
