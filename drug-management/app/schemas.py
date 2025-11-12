from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel, Field


# -------------------------------
# Medicine / Drug Schemas
# -------------------------------
class MedicineBase(BaseModel):
    name: str
    type: Optional[str] = None
    dose: Optional[str] = None
    cost: Optional[float] = None
    production_date: Optional[date] = None
    expiry_date: Optional[date] = None
    quantity: Optional[int] = None
    company_name: Optional[str] = None
    composition: Optional[str] = None  # for recommender


class MedicineCreate(MedicineBase):
    pass


class Medicine(MedicineBase):
    drug_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Supplier / Company Schemas
# -------------------------------
class SupplierBase(BaseModel):
    name: str
    address: Optional[str] = None
    phone: Optional[str] = None


class SupplierCreate(SupplierBase):
    pass


class Supplier(SupplierBase):
    company_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Purchase Schemas
# -------------------------------
class PurchaseBase(BaseModel):
    company_id: int
    drug_id: int
    date: date
    quantity: int
    cost: float


class PurchaseCreate(PurchaseBase):
    pass


class Purchase(PurchaseBase):
    purchase_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Sales Schemas
# -------------------------------
class SaleBase(BaseModel):
    drug_id: int
    quantity: int
    price: float
    total: float
    date: date


class SaleCreate(SaleBase):
    pass


class Sale(SaleBase):
    sale_id: int

    class Config:
        from_attributes = True


# -------------------------------
# History_Sales Schemas
# -------------------------------
class HistorySaleBase(BaseModel):
    sale_details: str
    user_name: str
    date: date
    time: str


class HistorySaleCreate(HistorySaleBase):
    pass


class HistorySale(HistorySaleBase):
    history_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Expiry Schemas
# -------------------------------
class ExpiryBase(BaseModel):
    product_code: str
    product_name: str
    expiry_date: date
    remaining_qty: int


class ExpiryCreate(ExpiryBase):
    pass


class Expiry(ExpiryBase):
    expiry_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Users / Staff Schemas
# -------------------------------
class UserBase(BaseModel):
    name: str
    dob: Optional[date] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    salary: Optional[float] = None
    password: str
    role: Optional[str] = "staff"


class UserCreate(UserBase):
    pass


class User(UserBase):
    user_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Login Schemas
# -------------------------------
class LoginBase(BaseModel):
    user_id: int
    login_type: str
    date: date
    time: str


class LoginCreate(LoginBase):
    pass


class Login(LoginBase):
    login_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Customer Schemas
# -------------------------------
class CustomerBase(BaseModel):
    name: str
    phone: str


class CustomerCreate(CustomerBase):
    pass


class Customer(CustomerBase):
    customer_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Messaging Schemas
# -------------------------------
class MessageBase(BaseModel):
    from_user: int
    to_user: int
    text: str
    datetime: datetime


class MessageCreate(MessageBase):
    pass


class Message(MessageBase):
    message_id: int

    class Config:
        from_attributes = True


# -------------------------------
# Feedback Schemas
# -------------------------------
class FeedbackBase(BaseModel):
    symptom: str
    drug_id: int
    count: Optional[int] = 1


class FeedbackCreate(FeedbackBase):
    pass


class Feedback(FeedbackBase):
    id: int
    last_used: Optional[datetime]

    class Config:
        from_attributes = True


# -------------------------------
# Recommender Response Schema
# -------------------------------
class RecommendationResponse(BaseModel):
    symptom: str
    recommended_drugs: List[Medicine]
