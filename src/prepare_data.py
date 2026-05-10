from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
SPLIT_DIR = ROOT / "data" / "splits"
PROCESSED_DIR = ROOT / "data" / "processed"

RANDOM_SEED = 42
TRAIN_RATIO = 0.8
VAL_RATIO = 0.1
TEST_RATIO = 0.1


def summarize_split(name: str, frame: pd.DataFrame) -> dict:
    counts = frame["target"].value_counts().sort_index()
    total = int(len(frame))
    return {
        "name": name,
        "rows": total,
        "label_0": int(counts.get(0, 0)),
        "label_1": int(counts.get(1, 0)),
        "label_0_ratio": float(counts.get(0, 0) / total) if total else 0.0,
        "label_1_ratio": float(counts.get(1, 0) / total) if total else 0.0,
    }


def main() -> None:
    train_path = RAW_DIR / "train.csv"
    if not train_path.exists():
        raise FileNotFoundError(f"Missing raw dataset: {train_path}")

    df = pd.read_csv(train_path)
    required_columns = {"id", "keyword", "location", "text", "target"}
    missing = required_columns.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    if abs(TRAIN_RATIO + VAL_RATIO + TEST_RATIO - 1.0) > 1e-9:
        raise ValueError("Split ratios must sum to 1.0")

    train_df, temp_df = train_test_split(
        df,
        test_size=VAL_RATIO + TEST_RATIO,
        random_state=RANDOM_SEED,
        stratify=df["target"],
    )

    val_df, test_df = train_test_split(
        temp_df,
        test_size=TEST_RATIO / (VAL_RATIO + TEST_RATIO),
        random_state=RANDOM_SEED,
        stratify=temp_df["target"],
    )

    SPLIT_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    train_df.to_csv(SPLIT_DIR / "train.csv", index=False)
    val_df.to_csv(SPLIT_DIR / "val.csv", index=False)
    test_df.to_csv(SPLIT_DIR / "test.csv", index=False)

    summary = {
        "dataset": "Natural Language Processing with Disaster Tweets",
        "official_kaggle_url": "https://www.kaggle.com/competitions/nlp-getting-started/data",
        "random_seed": RANDOM_SEED,
        "split_ratios": {
            "train": TRAIN_RATIO,
            "validation": VAL_RATIO,
            "internal_test": TEST_RATIO,
        },
        "raw_train_rows": int(len(df)),
        "splits": [
            summarize_split("train", train_df),
            summarize_split("validation", val_df),
            summarize_split("internal_test", test_df),
        ],
    }

    with (PROCESSED_DIR / "dataset_summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    pd.DataFrame(summary["splits"]).to_csv(
        PROCESSED_DIR / "split_summary.csv",
        index=False,
    )

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
