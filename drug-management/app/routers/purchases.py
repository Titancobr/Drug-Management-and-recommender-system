from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/purchases", tags=["Purchases"])

# CREATE purchase
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_purchase(company_id: int, drug_id: int, date: str, quantity: int, cost: float, db: Session = Depends(get_db)):
    purchase = models.Purchase(company_id=company_id, drug_id=drug_id, date=date, quantity=quantity, cost=cost)
    db.add(purchase)
    db.commit()
    db.refresh(purchase)
    return {"message": "Purchase added successfully", "purchase": purchase}

# READ all purchases
@router.get("/")
def get_purchases(db: Session = Depends(get_db)):
    purchases = db.query(models.Purchase).all()
    return {"total": len(purchases), "data": purchases}

# DELETE purchase
@router.delete("/{purchase_id}")
def delete_purchase(purchase_id: int, db: Session = Depends(get_db)):
    purchase = db.query(models.Purchase).filter(models.Purchase.purchase_id == purchase_id).first()
    if not purchase:
        raise HTTPException(status_code=404, detail="Purchase not found")
    db.delete(purchase)
    db.commit()
    return {"message": "Purchase deleted"}
