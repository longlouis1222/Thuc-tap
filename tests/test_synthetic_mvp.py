import unittest

import pandas as pd

from src.demo.synthetic_mvp import (
    build_patient_features,
    generate_synthetic_observations,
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
        train_count, test_count = run_smoke_test(n_patients=40, seed=7)
        self.assertEqual(train_count + test_count, 40)
        self.assertGreater(test_count, 0)


if __name__ == "__main__":
    unittest.main()
