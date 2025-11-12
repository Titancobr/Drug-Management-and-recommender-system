from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])

# CREATE supplier
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_supplier(name: str, address: str, phone: str, db: Session = Depends(get_db)):
    supplier = models.Supplier(name=name, address=address, phone=phone)
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    return {"message": "Supplier added successfully", "supplier": supplier}

# READ all suppliers
@router.get("/")
def get_suppliers(db: Session = Depends(get_db)):
    suppliers = db.query(models.Supplier).all()
    return {"total": len(suppliers), "data": suppliers}

# READ one supplier
@router.get("/{company_id}")
def get_supplier(company_id: int, db: Session = Depends(get_db)):
    supplier = db.query(models.Supplier).filter(models.Supplier.company_id == company_id).first()
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier

# UPDATE supplier
from pydantic import BaseModel
from typing import Optional

class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder

@router.put("/{company_id}")
def update_supplier(
    company_id: int,
    supplier_update: SupplierUpdate,
    db: Session = Depends(get_db)
):
    supplier = db.query(models.Supplier).filter(models.Supplier.company_id == company_id).first()
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    update_data = supplier_update.dict(exclude_unset=True)

    # Update fields dynamically
    for key, value in update_data.items():
        setattr(supplier, key, value)

    db.commit()
    db.refresh(supplier)
    return {"message": "Supplier updated successfully", "supplier": jsonable_encoder(supplier)}


# DELETE supplier
@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_supplier(company_id: int, db: Session = Depends(get_db)):
    supplier = db.query(models.Supplier).filter(models.Supplier.company_id == company_id).first()
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    db.delete(supplier)
    db.commit()
    return {"message": "Supplier deleted successfully"}
