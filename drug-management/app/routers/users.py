from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from .. import models
from ..database import get_db

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(name: str, dob: str, phone: str, address: str, salary: float, password: str, role: str, db: Session = Depends(get_db)):
    hashed_pw = bcrypt.hash(password)
    user = models.User(name=name, dob=dob, phone=phone, address=address, salary=salary, password=hashed_pw, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "User created successfully", "user": user}

@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
