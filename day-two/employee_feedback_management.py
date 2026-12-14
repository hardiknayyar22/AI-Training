from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "sqlite:///./employee_feedback.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class EmployeeFeedback(Base):
    __tablename__ = "employee_feedback"
    feedback_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String)
    department = Column(String)
    feedback_category = Column(String)
    rating = Column(Integer)
    comments = Column(String)

Base.metadata.create_all(bind=engine)

class FeedbackCreate(BaseModel):
    employee_name: str
    department: str
    feedback_category: str
    rating: int = Field(ge=1, le=5)
    comments: str

class FeedbackUpdate(BaseModel):
    rating: Optional[int] = Field(default=None, ge=1, le=5)
    comments: Optional[str] = None

app = FastAPI()

@app.post("/feedback")
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    new_feedback = EmployeeFeedback(
        employee_name=feedback.employee_name, department=feedback.department,
        feedback_category=feedback.feedback_category, rating=feedback.rating,
        comments=feedback.comments
    )
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    return new_feedback

@app.get("/feedback")
def get_all_feedback(db: Session = Depends(get_db)):
    return db.query(EmployeeFeedback).all()

@app.get("/feedback/department/{department}")
def get_feedback_by_department(department: str, db: Session = Depends(get_db)):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.department == department
    ).all()

@app.get("/feedback/{feedback_id}")
def get_feedback(feedback_id: int, db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedback_id
    ).first()
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback

@app.put("/feedback/{feedback_id}")
def update_feedback(feedback_id: int, feedback_data: FeedbackUpdate,
                    db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedback_id
    ).first()
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    update_data = feedback_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(feedback, field, value)
    db.commit()
    db.refresh(feedback)
    return feedback

@app.delete("/feedback/{feedback_id}")
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedback_id
    ).first()
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    db.delete(feedback)
    db.commit()
    return {"message": "Feedback deleted successfully"}
