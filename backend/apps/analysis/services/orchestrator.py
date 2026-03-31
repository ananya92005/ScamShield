import hashlib
import json

from django.core.cache import cache

from ml.inference import predict_job_probability

from .domain_checker import analyze_domain
from .rule_engine import analyze_rules
from .scoring import combine_signals


def _analysis_cache_key(job_description: str, company_name: str, email: str, url: str) -> str:
    payload = {
        "job_description": job_description.strip().lower(),
        "company_name": company_name.strip().lower(),
        "email": email.strip().lower(),
        "url": (url or "").strip().lower(),
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return f"analysis:{digest}"


def analyze_job_posting(job_description: str, company_name: str, email: str, url: str = "") -> dict:
    cache_key = _analysis_cache_key(job_description, company_name, email, url)
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    nlp_result = predict_job_probability(job_description)
    rule_result = analyze_rules(job_description)
    domain_result = analyze_domain(company_name=company_name, email=email, url=url)
    score_result = combine_signals(
        nlp_score=nlp_result["score"],
        rule_score=rule_result["score"],
        domain_score=domain_result["score"],
    )

    flags = list(dict.fromkeys(rule_result["flags"] + domain_result["flags"]))
    if not flags and score_result["fraud_score"] <= 30:
        explanation = "This posting looks comparatively legitimate. The language, rule checks, and company-domain signals do not show strong scam patterns."
    elif score_result["fraud_score"] <= 70:
        explanation = "This posting has mixed signals. It may be legitimate, but there are enough warning indicators to review the job details, recruiter identity, and company domain carefully."
    else:
        explanation = "This job contains several high-risk indicators across the machine learning model, rule-based analysis, and domain verification, which strongly suggests scam behavior."

    result = {
        "fraud_score": score_result["fraud_score"],
        "risk_level": score_result["risk_level"],
        "result_label": "Scam" if score_result["fraud_score"] >= 50 else "Legit",
        "flags": flags,
        "explanation": explanation,
        "ml_score": nlp_result["score"],
        "rule_score": rule_result["score"],
        "domain_score": domain_result["score"],
        "signal_breakdown": {
            "nlp_score": nlp_result["score"],
            "rule_score": rule_result["score"],
            "domain_score": domain_result["score"],
            "model_version": nlp_result.get("model_version", "unknown"),
            "domain_context": {
                "email_domain": domain_result["email_domain"],
                "url_domain": domain_result["url_domain"],
            },
        },
    }
    cache.set(cache_key, result)
    return result
