from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import schemas, recommender, models

router = APIRouter(
    prefix="/recommend",
    tags=["Recommender System"]
)


@router.get("/", response_model=schemas.RecommendationResponse)
def get_recommendations(
    symptoms: str = Query(..., description="Comma-separated list of symptoms"),
    top_k: int = Query(5, description="Number of top results to return"),
    db: Session = Depends(get_db)
):
    """
    🎯 Get medicine recommendations based on symptoms.
    Uses TF-IDF + symptom overlap from recommender.py logic.
    Also updates feedback statistics to improve future recommendations.
    """
    if not symptoms.strip():
        raise HTTPException(status_code=400, detail="Symptoms input cannot be empty")

    # Get recommendations
    drugs = recommender.recommend_by_symptoms(db, symptoms, top_k=top_k)

    # Record user feedback for learning (optional auto-update)
    for d in drugs:
        fb = db.query(models.Feedback).filter(
            models.Feedback.symptom == symptoms,
            models.Feedback.drug_id == d.drug_id
        ).first()
        if fb:
            fb.count += 1
        else:
            new_fb = models.Feedback(symptom=symptoms, drug_id=d.drug_id)
            db.add(new_fb)
    db.commit()

    # Return structured response
    return schemas.RecommendationResponse(
        symptom=symptoms,
        recommended_drugs=drugs
    )
