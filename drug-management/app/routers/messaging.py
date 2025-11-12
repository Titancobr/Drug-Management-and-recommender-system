from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db

router = APIRouter(prefix="/messages", tags=["Messaging"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def send_message(from_user: str, to_user: str, text: str, db: Session = Depends(get_db)):
    from datetime import datetime
    message = models.Message(from_user=from_user, to_user=to_user, text=text, date_time=datetime.now())
    db.add(message)
    db.commit()
    db.refresh(message)
    return {"message": "Message sent", "data": message}

@router.get("/")
def get_messages(db: Session = Depends(get_db)):
    return db.query(models.Message).all()
