from apps.analysis.models import RiskLevel


def combine_signals(nlp_score: float, rule_score: float, domain_score: float) -> dict:
    final_score = int(round(100 * ((0.55 * nlp_score) + (0.25 * rule_score) + (0.20 * domain_score))))
    if final_score >= 71:
        risk_level = RiskLevel.HIGH
    elif final_score >= 31:
        risk_level = RiskLevel.MEDIUM
    else:
        risk_level = RiskLevel.LOW

    return {
        "fraud_score": max(0, min(final_score, 100)),
        "risk_level": risk_level,
    }
