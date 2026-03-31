import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import joblib

from .preprocessing import preprocess_for_model
from .train import train_model


ARTIFACTS_DIR = Path(__file__).resolve().parent / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "model.pkl"
VECTORIZER_PATH = ARTIFACTS_DIR / "vectorizer.pkl"
METADATA_PATH = ARTIFACTS_DIR / "metadata.json"


@dataclass
class LoadedArtifacts:
    model: object
    vectorizer: object
    metadata: dict


@lru_cache(maxsize=1)
def load_artifacts() -> LoadedArtifacts:
    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists() or not METADATA_PATH.exists():
        train_model()

    with METADATA_PATH.open("r", encoding="utf-8") as metadata_file:
        metadata = json.load(metadata_file)

    return LoadedArtifacts(
        model=joblib.load(MODEL_PATH),
        vectorizer=joblib.load(VECTORIZER_PATH),
        metadata=metadata,
    )


def predict_job_probability(job_description: str) -> dict:
    artifacts = load_artifacts()
    processed = preprocess_for_model(job_description)
    features = artifacts.vectorizer.transform([processed])
    probability = float(artifacts.model.predict_proba(features)[0][1])
    return {
        "score": round(probability, 3),
        "label": "Scam" if probability >= 0.5 else "Legit",
        "model_version": artifacts.metadata.get("model_version", "unknown"),
    }
