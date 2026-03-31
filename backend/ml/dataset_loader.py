import csv
from pathlib import Path


DATASET_PATH = Path(__file__).resolve().parent / "data" / "job_postings.csv"


def load_training_rows() -> list[dict]:
    rows: list[dict] = []
    with DATASET_PATH.open("r", encoding="utf-8", newline="") as dataset_file:
        reader = csv.DictReader(dataset_file)
        for row in reader:
            rows.append(
                {
                    "text": (row.get("text") or "").strip(),
                    "label": int(row.get("label", 0)),
                }
            )
    if not rows:
        raise ValueError(f"No training rows found in {DATASET_PATH}")
    return rows
