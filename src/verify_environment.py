from __future__ import annotations

from pathlib import Path

import pandas as pd
import sklearn
import torch
import transformers
from transformers import AutoModelForSequenceClassification, AutoTokenizer


ROOT = Path(__file__).resolve().parents[1]
MODEL_PATHS = [
    ROOT / "models" / "hf" / "TinyBERT_General_4L_312D",
    ROOT / "models" / "hf" / "distilbert-base-uncased",
]
SPLIT_PATHS = [
    ROOT / "data" / "splits" / "train.csv",
    ROOT / "data" / "splits" / "val.csv",
    ROOT / "data" / "splits" / "test.csv",
]


def verify_data() -> None:
    for path in SPLIT_PATHS:
        frame = pd.read_csv(path)
        counts = frame["target"].value_counts().sort_index().to_dict()
        print(f"data {path.relative_to(ROOT)} shape={frame.shape} labels={counts}")


def verify_models(device: str) -> None:
    texts = [
        "There is a forest fire near my town",
        "This exam was a disaster",
    ]
    for path in MODEL_PATHS:
        tokenizer = AutoTokenizer.from_pretrained(path)
        model = AutoModelForSequenceClassification.from_pretrained(path, num_labels=2)
        model.to(device)
        model.eval()
        batch = tokenizer(
            texts,
            padding=True,
            truncation=True,
            max_length=128,
            return_tensors="pt",
        )
        batch = {key: value.to(device) for key, value in batch.items()}
        with torch.no_grad():
            output = model(**batch)
        print(
            "model",
            path.relative_to(ROOT),
            f"type={model.config.model_type}",
            f"logits_shape={tuple(output.logits.shape)}",
            f"device={next(model.parameters()).device}",
        )


def main() -> None:
    print(f"torch={torch.__version__}")
    print(f"transformers={transformers.__version__}")
    print(f"pandas={pd.__version__}")
    print(f"sklearn={sklearn.__version__}")
    print(f"cuda_available={torch.cuda.is_available()}")
    print(f"cuda_device_count={torch.cuda.device_count()}")
    if torch.cuda.is_available():
        for index in range(torch.cuda.device_count()):
            print(f"gpu_{index}={torch.cuda.get_device_name(index)}")
    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    verify_data()
    verify_models(device)


if __name__ == "__main__":
    main()
