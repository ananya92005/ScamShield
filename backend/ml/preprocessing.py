import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


STOPWORDS = set(ENGLISH_STOP_WORDS)


def normalize_text(text: str) -> str:
    text = (text or "").lower().strip()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9\s$]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize_text(text: str) -> list[str]:
    normalized = normalize_text(text)
    return [token for token in normalized.split() if token not in STOPWORDS and len(token) > 1]


def preprocess_for_model(text: str) -> str:
    return " ".join(tokenize_text(text))
