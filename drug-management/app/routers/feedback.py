from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Feedback, Medicine

router = APIRouter(prefix="/feedback", tags=["Feedback"])

# -----------------------------
# CREATE / RECORD feedback
# -----------------------------
@router.post("/", status_code=status.HTTP_201_CREATED)
def record_feedback(
    symptom: str = Query(..., description="Symptom described by user"),
    drug_id: int = Query(..., description="Selected drug ID"),
    db: Session = Depends(get_db),
):
    drug = db.query(Medicine).filter(Medicine.drug_id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")

    fb = db.query(Feedback).filter(Feedback.symptom == symptom, Feedback.drug_id == drug_id).first()

    if fb:
        fb.count += 1
    else:
        fb = Feedback(symptom=symptom, drug_id=drug_id, count=1)
        db.add(fb)

    db.commit()
    db.refresh(fb)
    return {"message": "Feedback recorded", "data": {"id": fb.id, "symptom": symptom, "drug_id": drug_id, "count": fb.count}}

# -----------------------------
# READ all feedback
# -----------------------------
@router.get("/")
def get_feedback(
    drug_id: int = Query(None, description="Filter by drug ID"),
    symptom: str = Query(None, description="Filter by symptom"),
    db: Session = Depends(get_db)
):
    query = db.query(Feedback)
    if drug_id is not None:
        query = query.filter(Feedback.drug_id == drug_id)
    if symptom:
        query = query.filter(Feedback.symptom.ilike(f"%{symptom}%"))
    feedback_list = query.all()
    return {"total": len(feedback_list), "data": feedback_list}

# -----------------------------
# READ single feedback by ID
# -----------------------------
@router.get("/{feedback_id}")
def get_feedback_by_id(feedback_id: int, db: Session = Depends(get_db)):
    fb = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not fb:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return fb

# -----------------------------
# UPDATE feedback
# -----------------------------
from pydantic import BaseModel
from typing import Optional

class FeedbackUpdate(BaseModel):
    symptom: Optional[str] = None
    drug_id: Optional[int] = None
    count: Optional[int] = None
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder

@router.put("/{feedback_id}")
def update_feedback(
    feedback_id: int,
    feedback_update: FeedbackUpdate,
    db: Session = Depends(get_db)
):
    fb = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not fb:
        raise HTTPException(status_code=404, detail="Feedback not found")

    update_data = feedback_update.dict(exclude_unset=True)

    # If updating drug_id, verify it exists
    if "drug_id" in update_data:
        drug = db.query(Medicine).filter(Medicine.drug_id == update_data["drug_id"]).first()
        if not drug:
            raise HTTPException(status_code=404, detail="Drug not found")

    # Update fields dynamically
    for key, value in update_data.items():
        setattr(fb, key, value)

    db.commit()
    db.refresh(fb)
    return {"message": "Feedback updated", "data": jsonable_encoder(fb)}

# -----------------------------
# DELETE feedback
# -----------------------------
@router.delete("/{feedback_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    fb = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not fb:
        raise HTTPException(status_code=404, detail="Feedback not found")

    db.delete(fb)
    db.commit()
    return {"message": "Feedback deleted"}
