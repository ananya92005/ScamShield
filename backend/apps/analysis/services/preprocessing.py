import re


def clean_text(text: str) -> str:
    lowered = text.lower().strip()
    lowered = re.sub(r"http\S+|www\.\S+", " ", lowered)
    lowered = re.sub(r"[^a-z0-9\s$]", " ", lowered)
    lowered = re.sub(r"\s+", " ", lowered)
    return lowered.strip()


def tokenize(text: str) -> list[str]:
    return clean_text(text).split()
