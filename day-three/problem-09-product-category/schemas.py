from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field

class CategoryBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    category_id: int
    category_name: str
    description: Optional[str]
    status: str

class ProductCreate(BaseModel):
    product_name: str = Field(min_length=2, max_length=150)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    brand: str
    category_id: int
    status: str = "Active"

class ProductUpdate(BaseModel):
    product_name: Optional[str] = Field(default=None, min_length=2)
    price: Optional[float] = Field(default=None, gt=0)
    quantity: Optional[int] = Field(default=None, ge=0)
    brand: Optional[str] = None
    category_id: Optional[int] = None
    status: Optional[str] = None

class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    product_id: int
    product_name: str
    price: float
    quantity: int
    brand: str
    category_id: int
    status: str
    category: Optional[CategoryBrief] = None

class CategoryCreate(BaseModel):
    category_name: str = Field(min_length=2, max_length=100)
    description: Optional[str] = None
    status: str = "Active"

class CategoryUpdate(BaseModel):
    category_name: Optional[str] = Field(default=None, min_length=2)
    description: Optional[str] = None
    status: Optional[str] = None

class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    category_id: int
    category_name: str
    description: Optional[str]
    status: str
    products: List[ProductResponse] = []
