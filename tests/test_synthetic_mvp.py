import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import pandas as pd

from src.demo.synthetic_mvp import (
    build_patient_features,
    generate_synthetic_observations,
    main,
    run_smoke_test,
)


class SyntheticMvpTests(unittest.TestCase):
    def test_generation_is_reproducible_and_target_is_patient_level(self) -> None:
        first = generate_synthetic_observations(n_patients=40, seed=7)
        second = generate_synthetic_observations(n_patients=40, seed=7)
        pd.testing.assert_frame_equal(first, second)
        self.assertTrue(first.groupby("patient_id")["demo_target"].nunique().eq(1).all())

    def test_features_exclude_target_and_smoke_test_predicts(self) -> None:
        observations = generate_synthetic_observations(n_patients=40, seed=7)
        features = build_patient_features(observations)
        self.assertNotIn("demo_target", features.columns)
        self.assertEqual(len(features), 40)
        first = run_smoke_test(n_patients=40, seed=7)
        second = run_smoke_test(n_patients=40, seed=7)
        self.assertEqual(first, second)
        self.assertEqual(first["train_patients"] + first["test_patients"], 40)
        for metric in ("accuracy", "roc_auc", "average_precision", "precision", "recall", "f1"):
            self.assertGreaterEqual(first[metric], 0.0)
            self.assertLessEqual(first[metric], 1.0)

    def test_cli_writes_explicitly_synthetic_metrics(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "synthetic_metrics.json"
            with redirect_stdout(StringIO()):
                main(["--patients", "40", "--seed", "7", "--output", str(output_path)])
            report = json.loads(output_path.read_text(encoding="utf-8"))

        self.assertEqual(report["scope"], "synthetic_only")
        self.assertEqual(report["target"]["name"], "demo_target")
        self.assertIn("not a clinical outcome", report["target"]["definition"])
        self.assertIn("not calibrated", report["generation"]["calibration"])
        self.assertEqual(set(report["metrics"]), {
            "accuracy",
            "roc_auc",
            "average_precision",
            "precision",
            "recall",
            "f1",
        })


if __name__ == "__main__":
    unittest.main()
