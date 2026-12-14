from sqlalchemy import Column, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from database import Base

class Customer(Base):
    __tablename__ = "customers"
    customer_id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255))
    status = Column(String(20), default="Active")
    orders = relationship("Order", back_populates="customer")

class Order(Base):
    __tablename__ = "orders"
    order_id = Column(Integer, primary_key=True, index=True)
    order_reference = Column(String(150), nullable=False)
    order_amount = Column(Numeric(12, 2), nullable=False)
    payment_method = Column(String(100), nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    status = Column(String(20), default="Active")
    customer = relationship("Customer", back_populates="orders")
