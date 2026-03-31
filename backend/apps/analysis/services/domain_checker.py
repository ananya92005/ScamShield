from urllib.parse import urlparse


FREE_EMAIL_PROVIDERS = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "proton.me", "icloud.com"}
SUSPICIOUS_DOMAIN_TOKENS = {"job", "jobs", "career", "careers", "hr", "recruit", "hiring", "offer"}


def _extract_domain(email: str) -> str:
    return email.split("@", 1)[-1].lower().strip()


def _extract_url_domain(url: str) -> str:
    if not url:
        return ""
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    return host[4:] if host.startswith("www.") else host


def _normalize_company(company_name: str) -> list[str]:
    cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in company_name)
    return [token for token in cleaned.split() if len(token) > 2]


def analyze_domain(company_name: str, email: str, url: str = "") -> dict:
    email_domain = _extract_domain(email)
    url_domain = _extract_url_domain(url)
    company_tokens = _normalize_company(company_name)
    flags: list[str] = []

    if email_domain in FREE_EMAIL_PROVIDERS:
        flags.append("Free email domain")

    if company_tokens and not any(token in email_domain for token in company_tokens):
        flags.append("Company and email domain mismatch")

    if url_domain and email_domain != url_domain and not email_domain.endswith(url_domain) and not url_domain.endswith(email_domain):
        flags.append("Email and website domain mismatch")

    email_domain_root = email_domain.split(".")[0]
    if any(token in email_domain_root for token in SUSPICIOUS_DOMAIN_TOKENS) and company_tokens and not any(
        token in email_domain_root for token in company_tokens
    ):
        flags.append("Suspicious recruiting-style domain")

    score = 0.0
    if "Free email domain" in flags:
        score += 0.4
    if "Company and email domain mismatch" in flags:
        score += 0.35
    if "Email and website domain mismatch" in flags:
        score += 0.25
    if "Suspicious recruiting-style domain" in flags:
        score += 0.2

    return {
        "flags": flags,
        "score": round(min(score, 1.0), 3),
        "email_domain": email_domain,
        "url_domain": url_domain,
    }
