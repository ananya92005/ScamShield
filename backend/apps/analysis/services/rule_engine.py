import re

from .preprocessing import clean_text


PAYMENT_PATTERNS = [
    "registration fee",
    "security deposit",
    "processing fee",
    "pay to apply",
    "training fee",
    "investment required",
    "payment before joining",
]

URGENCY_PATTERNS = [
    "urgent hiring",
    "apply immediately",
    "limited slots",
    "join today",
    "immediate joining",
    "hurry up",
]

FAKE_HR_PATTERNS = [
    "dear candidate",
    "dear applicant",
    "selected for interview",
    "whatsapp hr",
    "kindly send your details",
]


def _salary_flags(text: str) -> list[str]:
    flags: list[str] = []
    monthly_matches = re.findall(r"\$?\s?(\d{5,7})\s*(?:per month|monthly)", text)
    yearly_matches = re.findall(r"\$?\s?(\d{7,9})\s*(?:per year|annually)", text)
    if monthly_matches or yearly_matches:
        flags.append("Unrealistic salary")
    return flags


def analyze_rules(job_description: str) -> dict:
    cleaned = clean_text(job_description)
    flags: list[str] = []

    if any(pattern in cleaned for pattern in PAYMENT_PATTERNS):
        flags.append("Requests payment")
    if any(pattern in cleaned for pattern in URGENCY_PATTERNS):
        flags.append("Suspicious urgency")
    if any(pattern in cleaned for pattern in FAKE_HR_PATTERNS):
        flags.append("Suspicious HR language")
    flags.extend(_salary_flags(cleaned))

    exclamations = job_description.count("!")
    uppercase_ratio = sum(1 for char in job_description if char.isupper()) / max(len(job_description), 1)
    if exclamations >= 4 or uppercase_ratio > 0.25:
        flags.append("Aggressive formatting or grammar anomalies")

    suspicious_sentence_markers = [
        "kindly",
        "guaranteed",
        "selected candidate",
        "congratulations",
        "whatsapp",
        "telegram",
    ]
    if any(marker in cleaned for marker in suspicious_sentence_markers):
        flags.append("Suspicious grammar or recruiter wording")

    unique_flags = list(dict.fromkeys(flags))
    score = min(1.0, len(unique_flags) * 0.18)

    return {
        "flags": unique_flags,
        "score": round(score, 3),
    }
