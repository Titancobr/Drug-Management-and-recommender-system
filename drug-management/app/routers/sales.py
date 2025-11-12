from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/sales", tags=["Sales"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_sale(drug_id: int, quantity: int, price: float, total: float, date: str, db: Session = Depends(get_db)):
    sale = models.Sale(drug_id=drug_id, quantity=quantity, price=price, total=total, date=date)
    db.add(sale)
    db.commit()
    db.refresh(sale)
    return {"message": "Sale recorded successfully", "sale": sale}

@router.get("/")
def get_sales(db: Session = Depends(get_db)):
    sales = db.query(models.Sale).all()
    return {"total": len(sales), "data": sales}
