import sys
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.preprocess import (  # noqa: E402
    anonymize_dates,
    clean_features,
    chronological_split,
    normalize_columns,
)


def sample_hourly_data():
    return pd.DataFrame(
        {
            "instant": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "dteday": [
                "2011-01-01",
                "2011-01-01",
                "2011-01-01",
                "2011-01-01",
                "2011-01-01",
                "2011-01-02",
                "2011-01-02",
                "2011-01-02",
                "2011-01-02",
                "2011-01-02",
            ],
            "season": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            "yr": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "mnth": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            "hr": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
            "holiday": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "weekday": [6, 6, 6, 6, 6, 0, 0, 0, 0, 0],
            "workingday": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            "weathersit": [1, 1, 1, 2, 2, 1, 1, 2, 2, 3],
            "temp": [0.24, 0.22, None, 0.24, 0.24, 0.22, 0.20, 0.20, 0.18, 0.16],
            "atemp": [0.28, 0.27, 0.26, 0.28, 0.28, 0.27, 0.25, 0.25, 0.22, 0.20],
            "hum": [0.80, 0.80, 0.75, 0.75, 0.70, 0.70, 0.65, 0.65, 0.60, 0.60],
            "windspeed": [0.0, 0.0, 0.1, 0.1, 0.2, 0.2, 0.2, 0.3, 0.3, 5.0],
            "casual": [3, 8, 5, 3, 0, 0, 2, 1, 1, 4],
            "registered": [13, 32, 27, 10, 1, 1, 0, 2, 7, 6],
            "cnt": [16, 40, 32, 13, 1, 1, 2, 3, 8, 10],
        }
    )


class PreprocessTest(unittest.TestCase):
    def test_clean_features_removes_leakage_columns_and_fills_missing_values(self):
        cleaned = clean_features(sample_hourly_data())

        self.assertNotIn("instant", cleaned.columns)
        self.assertNotIn("casual", cleaned.columns)
        self.assertNotIn("registered", cleaned.columns)
        self.assertEqual(cleaned["temp"].isna().sum(), 0)
        self.assertEqual(cleaned["cnt"].isna().sum(), 0)

    def test_clean_features_clips_numeric_outliers(self):
        cleaned = clean_features(sample_hourly_data())

        self.assertLess(cleaned["windspeed"].max(), 5.0)

    def test_normalize_columns_scales_selected_columns_between_zero_and_one(self):
        cleaned = clean_features(sample_hourly_data())
        normalized = normalize_columns(cleaned, ["temp", "atemp", "hum", "windspeed", "cnt"])

        for column in ["temp", "atemp", "hum", "windspeed", "cnt"]:
            self.assertGreaterEqual(normalized[column].min(), 0)
            self.assertLessEqual(normalized[column].max(), 1)

    def test_anonymize_dates_replaces_real_date_with_relative_day_index(self):
        cleaned = clean_features(sample_hourly_data())
        anonymized = anonymize_dates(cleaned)

        self.assertNotIn("dteday", anonymized.columns)
        self.assertIn("day_index", anonymized.columns)
        self.assertEqual(anonymized["day_index"].tolist(), [0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

    def test_chronological_split_uses_seven_two_one_ratio_in_order(self):
        data = anonymize_dates(clean_features(sample_hourly_data()))
        train, val, test = chronological_split(data, train_ratio=0.7, val_ratio=0.2)

        self.assertEqual(len(train), 7)
        self.assertEqual(len(val), 2)
        self.assertEqual(len(test), 1)
        self.assertEqual(train.index.tolist(), [0, 1, 2, 3, 4, 5, 6])
        self.assertEqual(val.index.tolist(), [7, 8])
        self.assertEqual(test.index.tolist(), [9])


if __name__ == "__main__":
    unittest.main()
