import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import pandas as pd

from src.demo.synthetic_mvp import (
    build_feature_sets,
    generate_synthetic_cohort,
    main,
    run_experiment,
)


class SyntheticMvpTests(unittest.TestCase):
    def test_generation_is_reproducible_and_outcome_is_separate(self) -> None:
        first_observations, first_labels = generate_synthetic_cohort(n_subjects=80, seed=7)
        second_observations, second_labels = generate_synthetic_cohort(n_subjects=80, seed=7)
        pd.testing.assert_frame_equal(first_observations, second_observations)
        pd.testing.assert_series_equal(first_labels, second_labels)
        self.assertNotIn("synthetic_event_6h", first_observations.columns)
        self.assertEqual(len(first_labels), 80)
        _, longer_horizon_labels = generate_synthetic_cohort(
            n_subjects=80,
            prediction_horizon_hours=12,
            seed=7,
        )
        self.assertGreaterEqual(
            int(longer_horizon_labels.sum()),
            int(first_labels.sum()),
        )

    def test_feature_representations_and_experiment_metrics(self) -> None:
        observations, labels = generate_synthetic_cohort(n_subjects=80, seed=7)
        current, temporal = build_feature_sets(observations)
        self.assertEqual(len(current), 80)
        self.assertEqual(len(temporal), 80)
        self.assertNotIn("synthetic_event_6h", current.columns)
        self.assertNotIn("synthetic_event_6h", temporal.columns)
        self.assertEqual(set(current.index), set(labels.index))
        self.assertTrue(any(name.endswith("_slope_per_hour") for name in temporal.columns))

        first = run_experiment(n_subjects=80, seed=7)
        second = run_experiment(n_subjects=80, seed=7)
        self.assertEqual(first, second)
        self.assertEqual(first["split"]["train_subjects"] + first["split"]["test_subjects"], 80)
        self.assertEqual(
            set(first["results"]),
            {
                "logistic_regression_current_value",
                "logistic_regression_temporal_features",
                "random_forest_temporal_features",
            },
        )
        for metrics in first["results"].values():
            for value in metrics.values():
                self.assertGreaterEqual(value, 0.0)
                self.assertLessEqual(value, 1.0)

    def test_cli_writes_explicitly_synthetic_metrics(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "synthetic_metrics.json"
            data_output_path = Path(directory) / "prepared_synthetic_cohort.csv"
            with redirect_stdout(StringIO()):
                main([
                    "--subjects",
                    "80",
                    "--seed",
                    "7",
                    "--output",
                    str(output_path),
                    "--data-output",
                    str(data_output_path),
                ])
            report = json.loads(output_path.read_text(encoding="utf-8"))
            prepared = pd.read_csv(data_output_path)

        self.assertEqual(report["scope"], "synthetic_only")
        self.assertEqual(report["target"]["name"], "synthetic_event_6h")
        self.assertIn("not a clinical outcome", report["target"]["definition"])
        self.assertIn("not calibrated", report["generation"]["calibration"])
        self.assertEqual(len(report["models"]), 3)
        self.assertEqual(len(prepared), 80)
        self.assertEqual(set(prepared["split"]), {"train", "holdout"})
        self.assertEqual(
            prepared["synthetic_event_6h"].sum(),
            report["data"]["positive_subjects"],
        )
        self.assertTrue(any(name.startswith("temporal__") for name in prepared.columns))


if __name__ == "__main__":
    unittest.main()
