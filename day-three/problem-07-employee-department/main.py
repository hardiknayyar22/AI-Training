import logging
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse, EmployeeCreate, EmployeeUpdate, EmployeeResponse
import services

logging.basicConfig(filename="application.log", level=logging.INFO)
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Employee and Department Management API")

@app.post("/departments", response_model=DepartmentResponse, status_code=201)
def add_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    logging.info("Creating department")
    return services.create_department(db, data)

@app.get("/departments", response_model=list[DepartmentResponse])
def list_departments(db: Session = Depends(get_db)):
    return services.get_departments(db)

@app.get("/departments/{department_id}", response_model=DepartmentResponse)
def department_details(department_id: int, db: Session = Depends(get_db)):
    return services.get_department(db, department_id)

@app.put("/departments/{department_id}", response_model=DepartmentResponse)
def edit_department(department_id: int, data: DepartmentUpdate, db: Session = Depends(get_db)):
    return services.update_department(db, department_id, data)

@app.delete("/departments/{department_id}")
def remove_department(department_id: int, db: Session = Depends(get_db)):
    return services.delete_department(db, department_id)

@app.get("/employees/search", response_model=list[EmployeeResponse])
def search_salary(min_amount: float, max_amount: float, db: Session = Depends(get_db)):
    return services.search_employees(db, min_amount, max_amount)

@app.get("/employees/filter", response_model=list[EmployeeResponse])
def filter_employee(department_id: int, status: str, db: Session = Depends(get_db)):
    return services.filter_employees(db, department_id, status)

@app.get("/employees/top", response_model=list[EmployeeResponse])
def top_employee(limit: int = 3, db: Session = Depends(get_db)):
    return services.top_employees(db, limit)

@app.post("/employees", response_model=EmployeeResponse, status_code=201)
def add_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    logging.info("Creating employee")
    return services.create_employee(db, data)

@app.get("/employees", response_model=list[EmployeeResponse])
def list_employees(db: Session = Depends(get_db)):
    return services.get_employees(db)

@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def employee_details(employee_id: int, db: Session = Depends(get_db)):
    return services.get_employee(db, employee_id)

@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def edit_employee(employee_id: int, data: EmployeeUpdate, db: Session = Depends(get_db)):
    return services.update_employee(db, employee_id, data)

@app.delete("/employees/{employee_id}")
def remove_employee(employee_id: int, db: Session = Depends(get_db)):
    return services.delete_employee(db, employee_id)

@app.get("/departments/{department_id}/summary")
def get_department_summary(department_id: int, db: Session = Depends(get_db)):
    return services.department_summary(db, department_id)
