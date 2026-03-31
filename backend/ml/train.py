import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split

try:
    from .dataset_loader import load_training_rows
    from .preprocessing import preprocess_for_model
except ImportError:
    CURRENT_DIR = Path(__file__).resolve().parent
    if str(CURRENT_DIR) not in sys.path:
        sys.path.insert(0, str(CURRENT_DIR))
    from dataset_loader import load_training_rows
    from preprocessing import preprocess_for_model


ARTIFACTS_DIR = Path(__file__).resolve().parent / "artifacts"


def train_model() -> dict:
    rows = load_training_rows()
    texts = [preprocess_for_model(row["text"]) for row in rows]
    labels = [row["label"] for row in rows]

    x_train, x_test, y_train, y_test = train_test_split(
        texts,
        labels,
        test_size=0.25,
        random_state=42,
        stratify=labels,
    )

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1, max_df=0.95)
    x_train_features = vectorizer.fit_transform(x_train)
    x_test_features = vectorizer.transform(x_test)

    model = LogisticRegression(max_iter=1500, class_weight="balanced", random_state=42)
    model.fit(x_train_features, y_train)

    predictions = model.predict(x_test_features)
    metrics = {
        "accuracy": round(float(accuracy_score(y_test, predictions)), 4),
        "f1": round(float(f1_score(y_test, predictions)), 4),
        "classification_report": classification_report(y_test, predictions, output_dict=True),
        "trained_at": datetime.now(UTC).isoformat(),
        "dataset_size": len(rows),
        "model_version": "tfidf-logreg-v1",
    }

    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, ARTIFACTS_DIR / "model.pkl")
    joblib.dump(vectorizer, ARTIFACTS_DIR / "vectorizer.pkl")
    with (ARTIFACTS_DIR / "metadata.json").open("w", encoding="utf-8") as metadata_file:
        json.dump(metrics, metadata_file, indent=2)

    return metrics


if __name__ == "__main__":
    results = train_model()
    print(json.dumps(results, indent=2))
