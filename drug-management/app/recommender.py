from typing import List, Optional
from sqlalchemy.orm import Session
from difflib import SequenceMatcher
from math import log
from .models import  Medicine, Feedback


def _tfidf_score(symptoms: List[str], text: str, all_drugs_texts: List[str]) -> float:
    score = 0.0
    text_lower = text.lower()
    for word in symptoms:
        tf = text_lower.count(word) / max(1, len(text_lower.split()))
        df = sum(1 for doc in all_drugs_texts if word in doc)
        idf = log((1 + len(all_drugs_texts)) / (1 + df)) + 1
        score += tf * idf
    return score


def recommend_by_symptoms(
    db: Session,
    symptoms: str,
    top_k: int = 5,
    filter_type: Optional[str] = None,
    filter_company: Optional[str] = None,
):
    if not symptoms.strip():
        return []

    words = [w.lower() for w in symptoms.split()]
    all_drugs = db.query( Medicine).all()
    all_texts = [
        f"{d.name} {getattr(d, 'composition', '')} {d.type or ''} {d.company_name or ''}".lower()
        for d in all_drugs
    ]

    scored = []
    for drug, text in zip(all_drugs, all_texts):
        if filter_type and (drug.type or "").lower() != filter_type.lower():
            continue
        if filter_company and (drug.company_name or "").lower() != filter_company.lower():
            continue

        tfidf = _tfidf_score(words, text, all_texts)
        fuzzy = SequenceMatcher(None, symptoms.lower(), text).ratio()

        # --- Feedback learning part ---
        fb_score = 0
        feedbacks = db.query(Feedback).filter(Feedback.drug_id == drug.drug_id).all()
        for fb in feedbacks:
            if any(w in fb.symptom.lower() for w in words):
                fb_score += fb.count

        # Weighted blend of all scores
        final_score = (0.6 * tfidf) + (0.2 * fuzzy) + (0.2 * log(1 + fb_score))
        if final_score > 0:
            scored.append((final_score, drug))

    scored.sort(key=lambda x: -x[0])
    return [d for _, d in scored[:top_k]]
