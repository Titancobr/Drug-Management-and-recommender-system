from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def add_customer(name: str, phone: str, db: Session = Depends(get_db)):
    customer = models.Customer(name=name, phone=phone)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return {"message": "Customer added", "customer": customer}

@router.get("/")
def get_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()
