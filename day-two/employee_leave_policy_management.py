from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "sqlite:///./leave.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class EmployeeLeave(Base):
    __tablename__ = "employee_leaves"
    leave_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String)
    department = Column(String)
    leave_type = Column(String)
    number_of_days = Column(Integer)
    approval_status = Column(String, default="Pending")

Base.metadata.create_all(bind=engine)

class LeaveCreate(BaseModel):
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int = Field(ge=1, le=30)

class LeaveStatusUpdate(BaseModel):
    approval_status: Literal["Pending", "Approved", "Rejected"]

app = FastAPI()

@app.post("/leaves")
def apply_for_leave(leave: LeaveCreate, db: Session = Depends(get_db)):
    new_leave = EmployeeLeave(
        employee_name=leave.employee_name,
        department=leave.department,
        leave_type=leave.leave_type,
        number_of_days=leave.number_of_days,
        approval_status="Pending"
    )
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)
    return new_leave

@app.get("/leaves")
def get_all_leaves(db: Session = Depends(get_db)):
    return db.query(EmployeeLeave).all()

@app.get("/leaves/pending")
def get_pending_leaves(db: Session = Depends(get_db)):
    return db.query(EmployeeLeave).filter(
        EmployeeLeave.approval_status == "Pending"
    ).all()

@app.get("/leaves/{leave_id}")
def get_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(EmployeeLeave.leave_id == leave_id).first()
    if leave is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return leave

@app.put("/leaves/{leave_id}")
def update_leave_status(leave_id: int, leave_data: LeaveStatusUpdate,
                        db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(EmployeeLeave.leave_id == leave_id).first()
    if leave is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    leave.approval_status = leave_data.approval_status
    db.commit()
    db.refresh(leave)
    return leave

@app.delete("/leaves/{leave_id}")
def delete_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(EmployeeLeave.leave_id == leave_id).first()
    if leave is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    db.delete(leave)
    db.commit()
    return {"message": "Leave request deleted successfully"}
