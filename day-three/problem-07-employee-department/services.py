from fastapi import HTTPException
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from models import Department, Employee

def save_changes(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Duplicate record or database conflict")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error")

def get_department(db, item_id):
    item = db.query(Department).filter(Department.department_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return item

def get_employee(db, item_id):
    item = db.query(Employee).filter(Employee.employee_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return item

def create_department(db, data):
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Department(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def update_department(db, item_id, data):
    item = get_department(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_department(db, item_id):
    item = get_department(db, item_id)
    if item.employees:
        raise HTTPException(status_code=409, detail="Department has employees and cannot be deleted")
    db.delete(item)
    save_changes(db)
    return {"message": "Department deleted"}

def get_departments(db):
    return db.query(Department).all()

def create_employee(db, data):
    department = get_department(db, data.department_id)
    if department.status != "Active":
        raise HTTPException(status_code=400, detail="Department is inactive")
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Employee(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def update_employee(db, item_id, data):
    item = get_employee(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    if "department_id" in values:
        department = get_department(db, values["department_id"])
        if department.status != "Active":
            raise HTTPException(status_code=400, detail="Department is inactive")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_employee(db, item_id):
    item = get_employee(db, item_id)
    db.delete(item)
    save_changes(db)
    return {"message": "Employee deleted"}

def get_employees(db):
    return db.query(Employee).all()

def search_employees(db, minimum, maximum):
    if minimum > maximum:
        raise HTTPException(status_code=400, detail="Minimum salary cannot exceed maximum salary")
    return db.query(Employee).filter(Employee.salary >= minimum, Employee.salary <= maximum).all()

def filter_employees(db, department_id, status):
    if status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    return db.query(Employee).filter(Employee.department_id == department_id, Employee.status == status).all()

def department_summary(db, item_id):
    get_department(db, item_id)
    result = db.query(func.count(Employee.employee_id), func.sum(Employee.salary), func.avg(Employee.salary), func.min(Employee.salary), func.max(Employee.salary)).filter(Employee.department_id == item_id).first()
    return {"department_id": item_id, "count": result[0], "total": float(result[1] or 0), "average": float(result[2]) if result[2] is not None else None, "minimum": float(result[3]) if result[3] is not None else None, "maximum": float(result[4]) if result[4] is not None else None}

def top_employees(db, limit):
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")
    return db.query(Employee).order_by(Employee.salary.desc(), Employee.employee_id.asc()).limit(limit).all()
