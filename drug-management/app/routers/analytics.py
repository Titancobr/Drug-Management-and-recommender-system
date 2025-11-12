from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/sales_summary")
def sales_summary(db: Session = Depends(get_db)):
    total_sales = db.query(models.Sale).count()
    total_revenue = sum(s.total for s in db.query(models.Sale).all())
    return {"total_sales": total_sales, "total_revenue": total_revenue}

@router.get("/low_stock")
def low_stock(db: Session = Depends(get_db)):
    low_stock = db.query(models.Medicine).filter(models.Medicine.quantity < 10).all()
    return {"low_stock_items": low_stock}
