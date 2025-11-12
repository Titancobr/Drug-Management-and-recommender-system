from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from sqlalchemy.sql import func
from .database import Base

# ----------------------- Medicine / Drugs -----------------------
class Medicine(Base):
    __tablename__ = "medicines"

    drug_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50))
    dose = Column(String(50))
    cost = Column(Float)
    production_date = Column(Date)
    expiry_date = Column(Date)
    quantity = Column(Integer)
    company_name = Column(String(100))

    # Relationships
    purchases = relationship("Purchase", back_populates="medicine")
    sales = relationship("Sale", back_populates="medicine")


# ----------------------- Company / Supplier -----------------------
class Supplier(Base):
    __tablename__ = "suppliers"

    company_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    address = Column(String(200))
    phone = Column(String(20))

    purchases = relationship("Purchase", back_populates="supplier")


# ----------------------- Purchase -----------------------
class Purchase(Base):
    __tablename__ = "purchases"

    purchase_id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("suppliers.company_id"))
    drug_id = Column(Integer, ForeignKey("medicines.drug_id"))
    date = Column(Date)
    quantity = Column(Integer)
    cost = Column(Float)

    supplier = relationship("Supplier", back_populates="purchases")
    medicine = relationship("Medicine", back_populates="purchases")


# ----------------------- Sales / Transactions -----------------------
class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(Integer, primary_key=True, index=True)
    drug_id = Column(Integer, ForeignKey("medicines.drug_id"))
    quantity = Column(Integer)
    price = Column(Float)
    total = Column(Float)
    date = Column(Date)

    medicine = relationship("Medicine", back_populates="sales")


# ----------------------- History of Sales -----------------------
class HistorySales(Base):
    __tablename__ = "history_sales"

    history_id = Column(Integer, primary_key=True, index=True)
    sale_details = Column(String(300))
    user_name = Column(String(100))
    date = Column(Date)
    time = Column(String(20))


# ----------------------- Expiry Info -----------------------
class Expiry(Base):
    __tablename__ = "expiry"

    expiry_id = Column(Integer, primary_key=True, index=True)
    product_code = Column(String(50))
    product_name = Column(String(100))
    expiry_date = Column(Date)
    remaining_qty = Column(Integer)


# ----------------------- Users / Staff -----------------------
class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    dob = Column(Date)
    phone = Column(String(20))
    address = Column(String(200))
    salary = Column(Float)
    password = Column(String(255))
    role = Column(String(50))

    logins = relationship("Login", back_populates="user")


# ----------------------- Login History -----------------------
class Login(Base):
    __tablename__ = "logins"

    login_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    login_type = Column(String(50))
    date = Column(Date)
    time = Column(String(20))

    user = relationship("User", back_populates="logins")


# ----------------------- Customers -----------------------
class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    phone = Column(String(20))


# ----------------------- Messaging -----------------------
class Message(Base):
    __tablename__ = "messages"

    message_id = Column(Integer, primary_key=True, index=True)
    from_user = Column(String(100))
    to_user = Column(String(100))
    text = Column(String(500))
    date_time = Column(DateTime, default=datetime.now)

class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True, index=True)
    symptom = Column(String(255), index=True)
    drug_id = Column(Integer, ForeignKey("medicines.drug_id"))
    count = Column(Integer, default=1)
    last_used = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
