"""Compare temporal prediction pipelines on synthetic-only data."""

from __future__ import annotations

import argparse
import json
import math
import random
from collections.abc import Sequence
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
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
TARGET = "synthetic_event_6h"


def _sigmoid(value: float) -> float:
    return 1 / (1 + math.exp(-value))


def generate_synthetic_cohort(
    n_subjects: int = 800,
    observation_hours: int = 24,
    prediction_horizon_hours: int = 6,
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.Series]:
    if n_subjects < 40:
        raise ValueError("n_subjects must be at least 40 for stratified train/test evaluation")
    if observation_hours < 2:
        raise ValueError("observation_hours must be at least 2")
    if prediction_horizon_hours < 1:
        raise ValueError("prediction_horizon_hours must be positive")

    rng = random.Random(seed)
    rows = []
    labels = {}
    for subject_index in range(n_subjects):
        subject_id = f"SYNTHETIC_{subject_index:04d}"
        latent_risk = rng.gauss(0, 1)
        hourly_event_probability = _sigmoid(-3.3 + latent_risk)
        event_probability = 1 - (
            1 - hourly_event_probability
        ) ** prediction_horizon_hours
        labels[subject_id] = int(rng.random() < event_probability)

        baseline = {
            "HR": rng.gauss(76, 8),
            "RespRate": rng.gauss(17, 2),
            "MAP": rng.gauss(88, 7),
            "SaO2": rng.gauss(97, 1),
            "Temp": rng.gauss(36.8, 0.3),
        }
        slopes = {
            "HR": 0.03 + 0.55 * latent_risk,
            "RespRate": 0.015 + 0.15 * latent_risk,
            "MAP": -0.02 - 0.34 * latent_risk,
            "SaO2": -0.005 - 0.07 * latent_risk,
            "Temp": 0.001 + 0.02 * latent_risk,
        }

        for hour in range(observation_hours):
            row = {"subject_id": subject_id, "hour": hour}
            for vital in VITALS:
                row[vital] = baseline[vital] + slopes[vital] * hour + rng.gauss(0, 0.8)
            rows.append(row)

    observations = pd.DataFrame(rows)
    outcomes = pd.Series(labels, name=TARGET, dtype="int64").sort_index()
    return observations, outcomes


def build_feature_sets(observations: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    required = {"subject_id", "hour", *VITALS}
    missing = required.difference(observations.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    if observations.empty:
        raise ValueError("observations must not be empty")
    if observations[list(VITALS)].isna().any().any():
        raise ValueError("synthetic observations must not contain missing vital values")

    current_rows = []
    temporal_rows = []
    for subject_id, subject in observations.groupby("subject_id", sort=True):
        subject = subject.sort_values("hour")
        hours = subject["hour"].astype(float).tolist()
        if len(set(hours)) != len(hours):
            raise ValueError(f"Duplicate observation hour for {subject_id}")

        mean_hour = sum(hours) / len(hours)
        hour_variance = sum((hour - mean_hour) ** 2 for hour in hours)
        current = {}
        temporal = {}
        for vital in VITALS:
            values = subject[vital].astype(float).tolist()
            mean_value = sum(values) / len(values)
            variance = sum((value - mean_value) ** 2 for value in values) / len(values)
            covariance = sum(
                (hour - mean_hour) * (value - mean_value)
                for hour, value in zip(hours, values)
            )
            current[f"{vital}_current"] = values[-1]
            temporal[f"{vital}_mean"] = mean_value
            temporal[f"{vital}_std"] = math.sqrt(variance)
            temporal[f"{vital}_slope_per_hour"] = (
                covariance / hour_variance if hour_variance else 0.0
            )
        current_rows.append((subject_id, current))
        temporal_rows.append((subject_id, temporal))

    current_features = pd.DataFrame.from_dict(
        dict(current_rows), orient="index"
    ).sort_index()
    temporal_features = pd.DataFrame.from_dict(
        dict(temporal_rows), orient="index"
    ).sort_index()
    return current_features, temporal_features


def _evaluate(
    model: object,
    x_train: pd.DataFrame,
    x_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
) -> dict[str, float]:
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    probabilities = model.predict_proba(x_test)[:, 1]
    return {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "average_precision": float(average_precision_score(y_test, probabilities)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
    }


def run_experiment(
    n_subjects: int = 800,
    observation_hours: int = 24,
    prediction_horizon_hours: int = 6,
    seed: int = 42,
    data_output_path: Path | None = None,
) -> dict[str, object]:
    observations, labels = generate_synthetic_cohort(
        n_subjects=n_subjects,
        observation_hours=observation_hours,
        prediction_horizon_hours=prediction_horizon_hours,
        seed=seed,
    )
    current_features, temporal_features = build_feature_sets(observations)
    labels = labels.reindex(current_features.index)
    if labels.isna().any() or labels.nunique() != 2 or labels.value_counts().min() < 2:
        raise ValueError("Synthetic cohort must contain both outcome classes")

    train_ids, test_ids = train_test_split(
        labels.index.tolist(),
        test_size=0.25,
        random_state=seed,
        stratify=labels.tolist(),
    )
    y_train = labels.loc[train_ids]
    y_test = labels.loc[test_ids]
    prepared_dataset = (
        current_features.add_prefix("current__")
        .join(temporal_features.add_prefix("temporal__"))
        .join(labels)
        .rename_axis("synthetic_subject_id")
        .reset_index()
    )
    train_id_set = set(train_ids)
    prepared_dataset["split"] = prepared_dataset["synthetic_subject_id"].map(
        lambda subject_id: "train" if subject_id in train_id_set else "holdout"
    )
    if data_output_path is not None:
        data_output_path.parent.mkdir(parents=True, exist_ok=True)
        prepared_dataset.to_csv(data_output_path, index=False)

    configurations = {
        "logistic_regression_current_value": (
            make_pipeline(
                StandardScaler(),
                LogisticRegression(max_iter=1000, random_state=seed),
            ),
            current_features,
        ),
        "logistic_regression_temporal_features": (
            make_pipeline(
                StandardScaler(),
                LogisticRegression(max_iter=1000, random_state=seed),
            ),
            temporal_features,
        ),
        "random_forest_temporal_features": (
            RandomForestClassifier(
                n_estimators=200,
                min_samples_leaf=4,
                class_weight="balanced",
                random_state=seed,
                n_jobs=1,
            ),
            temporal_features,
        ),
    }

    results = {}
    for name, (model, features) in configurations.items():
        results[name] = _evaluate(
            model,
            features.loc[train_ids],
            features.loc[test_ids],
            y_train,
            y_test,
        )

    return {
        "data": {
            "n_synthetic_subjects": n_subjects,
            "observation_window_hours": observation_hours,
            "prediction_horizon_hours": prediction_horizon_hours,
            "seed": seed,
            "positive_subjects": int(labels.sum()),
            "negative_subjects": int(n_subjects - labels.sum()),
        },
        "split": {
            "method": "stratified subject-level holdout",
            "train_subjects": len(train_ids),
            "test_subjects": len(test_ids),
            "test_positive_subjects": int(y_test.sum()),
            "test_negative_subjects": int(len(y_test) - y_test.sum()),
        },
        "results": results,
    }


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Compare temporal models on synthetic-only data, not clinical evidence."
    )
    parser.add_argument("--subjects", type=int, default=800)
    parser.add_argument("--observation-hours", type=int, default=24)
    parser.add_argument("--horizon-hours", type=int, default=6)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "reports" / "synthetic_mvp" / "synthetic_demo_metrics.json",
    )
    parser.add_argument(
        "--data-output",
        type=Path,
        default=ROOT / "reports" / "synthetic_mvp" / "prepared_synthetic_cohort.csv",
    )
    args = parser.parse_args(argv)

    experiment = run_experiment(
        n_subjects=args.subjects,
        observation_hours=args.observation_hours,
        prediction_horizon_hours=args.horizon_hours,
        seed=args.seed,
        data_output_path=args.data_output,
    )
    report = {
        "scope": "synthetic_only",
        "generation": {
            "method": (
                "hand-specified synthetic vital-sign trajectories; future-window "
                "event label sampled from latent synthetic risk"
            ),
            "calibration": "not calibrated to Challenge 2012 or MIMIC-IV patient distributions",
        },
        "target": {
            "name": TARGET,
            "definition": (
                "synthetic event sampled for the prediction horizon; not a clinical outcome"
            ),
        },
        "feature_sets": {
            "current_value": "last observed value in the observation window",
            "temporal_features": "mean, standard deviation, and linear slope over the observation window",
        },
        "models": experiment["results"],
        "data": experiment["data"],
        "split": experiment["split"],
        "metric_scope": "synthetic subject-level holdout only; not clinical performance",
        "interpretation": (
            "Software demonstration only. Results depend on the synthetic generator and "
            "do not estimate clinical predictive performance or answer clinical research questions."
        ),
    }
    output_path = args.output.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    data_output_path = args.data_output.resolve()

    print("SYNTHETIC DATA ONLY: results are not clinical evidence.")
    print(
        f"Subjects: {args.subjects}; observation: {args.observation_hours}h; "
        f"synthetic prediction horizon: {args.horizon_hours}h"
    )
    print(
        f"Subject split: {experiment['split']['train_subjects']} train, "
        f"{experiment['split']['test_subjects']} holdout"
    )
    print("Model / feature-set comparison (synthetic holdout):")
    for name, metrics in experiment["results"].items():
        print(
            f"  {name}: ROC-AUC={metrics['roc_auc']:.3f}, "
            f"AP={metrics['average_precision']:.3f}, F1={metrics['f1']:.3f}"
        )
    print(f"Machine-readable output: {output_path}")
    print(f"Prepared synthetic feature/label table: {data_output_path}")
    print("Do not interpret these values as patient-data model performance.")


if __name__ == "__main__":
    main()
