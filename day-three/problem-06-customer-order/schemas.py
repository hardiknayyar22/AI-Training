from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field

class CustomerBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    customer_id: int
    customer_name: str
    description: Optional[str]
    status: str

class OrderCreate(BaseModel):
    order_reference: str = Field(min_length=2, max_length=150)
    order_amount: float = Field(gt=0)
    payment_method: str
    customer_id: int
    status: str = "Active"

class OrderUpdate(BaseModel):
    order_reference: Optional[str] = Field(default=None, min_length=2)
    order_amount: Optional[float] = Field(default=None, gt=0)
    payment_method: Optional[str] = None
    customer_id: Optional[int] = None
    status: Optional[str] = None

class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    order_id: int
    order_reference: str
    order_amount: float
    payment_method: str
    customer_id: int
    status: str
    customer: Optional[CustomerBrief] = None

class CustomerCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    description: Optional[str] = None
    status: str = "Active"

class CustomerUpdate(BaseModel):
    customer_name: Optional[str] = Field(default=None, min_length=2)
    description: Optional[str] = None
    status: Optional[str] = None

class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    customer_id: int
    customer_name: str
    description: Optional[str]
    status: str
    orders: List[OrderResponse] = []
