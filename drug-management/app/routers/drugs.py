from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(
    prefix="/drugs",
    tags=["Drugs / Medicines"]
)

# -----------------------------
# CREATE new medicine
# -----------------------------
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_medicine(
    name: str,
    type: str,
    dose: str,
    cost: float,
    selling_price: float,
    production_date: str,
    expiry_date: str,
    quantity: int,
    company_name: str,
    db: Session = Depends(get_db)
):
    new_medicine = models.Medicine(
        name=name,
        type=type,
        dose=dose,
        cost=cost,
        selling_price=selling_price,
        production_date=production_date,
        expiry_date=expiry_date,
        quantity=quantity,
        company_name=company_name
    )
    db.add(new_medicine)
    db.commit()
    db.refresh(new_medicine)
    return {"message": "Medicine added successfully", "medicine": new_medicine}


# -----------------------------
# READ all medicines
# -----------------------------
@router.get("/")
def get_all_medicines(db: Session = Depends(get_db)):
    medicines = db.query(models.Medicine).all()
    return {"total": len(medicines), "data": medicines}


# -----------------------------
# READ single medicine by ID
# -----------------------------
@router.get("/{drug_id}")
def get_medicine(drug_id: int, db: Session = Depends(get_db)):
    medicine = db.query(models.Medicine).filter(models.Medicine.drug_id == drug_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    return medicine


# -----------------------------
# UPDATE medicine
# -----------------------------
from pydantic import BaseModel
from typing import Optional

class MedicineUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    dose: Optional[str] = None
    cost: Optional[float] = None
    selling_price: Optional[float] = None
    quantity: Optional[int] = None

@router.put("/{drug_id}")
def update_medicine(drug_id: int, medicine_update: MedicineUpdate, db: Session = Depends(get_db)):
    medicine = db.query(models.Medicine).filter(models.Medicine.drug_id == drug_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")

    for key, value in medicine_update.dict(exclude_unset=True).items():
        setattr(medicine, key, value)

    db.commit()
    db.refresh(medicine)
    return {"message": "Medicine updated successfully", "medicine": medicine}

# -----------------------------
# DELETE medicine
# -----------------------------
@router.delete("/{drug_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_medicine(drug_id: int, db: Session = Depends(get_db)):
    medicine = db.query(models.Medicine).filter(models.Medicine.drug_id == drug_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")

    db.delete(medicine)
    db.commit()
    return {"message": "Medicine deleted successfully"}


# -----------------------------
# GET medicines nearing expiry
# -----------------------------
@router.get("/expiry/soon")
def get_near_expiry_medicines(db: Session = Depends(get_db)):
    from datetime import date, timedelta
    today = date.today()
    threshold = today + timedelta(days=30)
    medicines = db.query(models.Medicine).filter(models.Medicine.expiry_date <= threshold).all()
    return {"total": len(medicines), "data": medicines}
