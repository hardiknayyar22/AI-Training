from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field

class DepartmentBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_id: int
    department_name: str
    description: Optional[str]
    status: str

class EmployeeCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=150)
    salary: float = Field(gt=0)
    city: str = Field(min_length=1)
    department_id: int
    status: str = "Active"

class EmployeeUpdate(BaseModel):
    employee_name: Optional[str] = Field(default=None, min_length=2)
    salary: Optional[float] = Field(default=None, gt=0)
    city: Optional[str] = None
    department_id: Optional[int] = None
    status: Optional[str] = None

class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    employee_id: int
    employee_name: str
    salary: float
    city: str
    department_id: int
    status: str
    department: Optional[DepartmentBrief] = None

class DepartmentCreate(BaseModel):
    department_name: str = Field(min_length=2, max_length=100)
    description: Optional[str] = None
    status: str = "Active"

class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = Field(default=None, min_length=2)
    description: Optional[str] = None
    status: Optional[str] = None

class DepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_id: int
    department_name: str
    description: Optional[str]
    status: str
    employees: List[EmployeeResponse] = []
