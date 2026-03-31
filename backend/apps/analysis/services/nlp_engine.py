from dataclasses import dataclass
from functools import lru_cache

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from .preprocessing import clean_text


@dataclass
class ScamClassifier:
    vectorizer: TfidfVectorizer
    model: LogisticRegression

    def predict_score(self, text: str) -> float:
        cleaned = clean_text(text)
        matrix = self.vectorizer.transform([cleaned])
        probability = self.model.predict_proba(matrix)[0][1]
        return float(round(probability, 3))


@lru_cache(maxsize=1)
def get_classifier() -> ScamClassifier:
    dataset = [
        ("urgent hiring work from home no experience required registration fee apply immediately", 1),
        ("pay security deposit before interview limited slots whatsapp hr now", 1),
        ("selected candidate send aadhaar and bank details immediately", 1),
        ("earn 500000 per month from mobile quick joining", 1),
        ("software engineer role with python django experience healthcare startup", 0),
        ("product manager role requiring stakeholder communication and agile delivery", 0),
        ("data analyst opening with sql tableau and reporting responsibilities", 0),
        ("customer support executive with fixed salary benefits and office location", 0),
        ("senior backend developer with api design postgres redis and docker experience", 0),
        ("job offer pay training fee to confirm your seat urgent response required", 1),
    ]
    texts = [clean_text(item[0]) for item in dataset]
    labels = [item[1] for item in dataset]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)
    features = vectorizer.fit_transform(texts)
    model = LogisticRegression(max_iter=1000)
    model.fit(features, labels)
    return ScamClassifier(vectorizer=vectorizer, model=model)


def analyze_text(job_description: str) -> dict:
    classifier = get_classifier()
    score = classifier.predict_score(job_description)
    label = "Scam" if score >= 0.5 else "Legit"
    return {
        "score": score,
        "label": label,
    }
