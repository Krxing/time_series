"""Preprocessing pipeline for the UCI Bike Sharing Dataset.

The project uses hour.csv as the main time-series dataset. day.csv is kept as
raw reference data because it has a different time granularity.
"""

from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
SPLIT_DIR = PROJECT_ROOT / "data" / "splits"

LEAKAGE_COLUMNS = ["instant", "casual", "registered"]
NORMALIZE_COLUMNS = ["temp", "atemp", "hum", "windspeed", "cnt"]


def load_hour_data(raw_dir=RAW_DIR):
    """Load the hourly bike sharing dataset."""
    path = Path(raw_dir) / "hour.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing raw data file: {path}")
    return pd.read_csv(path)


def _fill_missing_values(df):
    result = df.copy()
    numeric_columns = result.select_dtypes(include=[np.number]).columns
    non_numeric_columns = [column for column in result.columns if column not in numeric_columns]

    for column in numeric_columns:
        result[column] = result[column].fillna(result[column].median())

    for column in non_numeric_columns:
        mode = result[column].mode(dropna=True)
        if not mode.empty:
            result[column] = result[column].fillna(mode.iloc[0])

    return result


def _clip_iqr_outliers(df, columns):
    result = df.copy()
    for column in columns:
        if column not in result.columns:
            continue
        q1 = result[column].quantile(0.25)
        q3 = result[column].quantile(0.75)
        iqr = q3 - q1
        if pd.isna(iqr) or iqr == 0:
            continue
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        result[column] = result[column].clip(lower=lower, upper=upper)
    return result


def clean_features(df):
    """Clean missing values, clip numeric outliers, and remove leakage columns."""
    result = df.copy()
    result = result.drop_duplicates()

    if "dteday" in result.columns:
        result["dteday"] = pd.to_datetime(result["dteday"])
        sort_columns = ["dteday"]
        if "hr" in result.columns:
            sort_columns.append("hr")
        result = result.sort_values(sort_columns)

    result = _fill_missing_values(result)
    outlier_columns = [column for column in NORMALIZE_COLUMNS if column in result.columns]
    result = _clip_iqr_outliers(result, outlier_columns)
    result = result.drop(columns=[column for column in LEAKAGE_COLUMNS if column in result.columns])

    return result


def normalize_columns(df, columns):
    """Apply min-max normalization to selected numeric columns."""
    result = df.copy()
    for column in columns:
        if column not in result.columns:
            continue
        min_value = result[column].min()
        max_value = result[column].max()
        if pd.isna(min_value) or pd.isna(max_value) or max_value == min_value:
            result[column] = 0.0
        else:
            result[column] = (result[column] - min_value) / (max_value - min_value)
    return result


def anonymize_dates(df):
    """Replace real dates with a relative day index."""
    result = df.copy()
    result["dteday"] = pd.to_datetime(result["dteday"])
    first_day = result["dteday"].min()
    result["day_index"] = (result["dteday"] - first_day).dt.days
    result = result.drop(columns=["dteday"])
    return result


def chronological_split(df, train_ratio=0.7, val_ratio=0.2):
    """Split data in chronological order with a 7:2:1 default ratio."""
    total = len(df)
    train_end = int(total * train_ratio)
    val_end = train_end + int(total * val_ratio)
    train = df.iloc[:train_end].copy()
    val = df.iloc[train_end:val_end].copy()
    test = df.iloc[val_end:].copy()
    return train, val, test


def preprocess(df):
    """Run the complete preprocessing flow for the hourly dataset."""
    cleaned = clean_features(df)
    normalized = normalize_columns(cleaned, NORMALIZE_COLUMNS)
    anonymized = anonymize_dates(normalized)
    return anonymized


def write_outputs(processed):
    """Write cleaned data and chronological train/validation/test splits."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SPLIT_DIR.mkdir(parents=True, exist_ok=True)

    processed_path = PROCESSED_DIR / "hour_cleaned.csv"
    processed.to_csv(processed_path, index=False)

    train, val, test = chronological_split(processed)
    split_paths = {
        "train": SPLIT_DIR / "train.csv",
        "val": SPLIT_DIR / "val.csv",
        "test": SPLIT_DIR / "test.csv",
    }

    train.reset_index(drop=True).to_csv(split_paths["train"], index=False)
    val.reset_index(drop=True).to_csv(split_paths["val"], index=False)
    test.reset_index(drop=True).to_csv(split_paths["test"], index=False)

    return processed_path, split_paths, (len(train), len(val), len(test))


def main():
    df = load_hour_data()
    processed = preprocess(df)
    processed_path, split_paths, split_sizes = write_outputs(processed)

    print(f"Processed data: {processed_path}")
    print(f"Train data: {split_paths['train']} ({split_sizes[0]} rows)")
    print(f"Validation data: {split_paths['val']} ({split_sizes[1]} rows)")
    print(f"Test data: {split_paths['test']} ({split_sizes[2]} rows)")


if __name__ == "__main__":
    main()
