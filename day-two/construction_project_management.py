from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "sqlite:///./construction.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ConstructionProject(Base):
    __tablename__ = "construction_projects"
    project_id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String)
    location = Column(String)
    project_manager = Column(String)
    budget = Column(Float)
    completion_percentage = Column(Integer)

Base.metadata.create_all(bind=engine)

class ProjectCreate(BaseModel):
    project_name: str
    location: str
    project_manager: str
    budget: float = Field(gt=0)
    completion_percentage: int = Field(ge=0, le=100)

class ProjectUpdate(BaseModel):
    project_name: Optional[str] = None
    location: Optional[str] = None
    project_manager: Optional[str] = None
    budget: Optional[float] = Field(default=None, gt=0)
    completion_percentage: Optional[int] = Field(default=None, ge=0, le=100)

app = FastAPI()

@app.post("/projects")
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    new_project = ConstructionProject(
        project_name=project.project_name, location=project.location,
        project_manager=project.project_manager, budget=project.budget,
        completion_percentage=project.completion_percentage
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project

@app.get("/projects")
def get_projects(db: Session = Depends(get_db)):
    return db.query(ConstructionProject).all()

@app.get("/projects/below-50")
def get_projects_below_50(db: Session = Depends(get_db)):
    return db.query(ConstructionProject).filter(
        ConstructionProject.completion_percentage < 50
    ).all()

@app.get("/projects/{project_id}")
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(ConstructionProject).filter(
        ConstructionProject.project_id == project_id
    ).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.put("/projects/{project_id}")
def update_project(project_id: int, project_data: ProjectUpdate,
                   db: Session = Depends(get_db)):
    project = db.query(ConstructionProject).filter(
        ConstructionProject.project_id == project_id
    ).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    update_data = project_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project

@app.delete("/projects/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(ConstructionProject).filter(
        ConstructionProject.project_id == project_id
    ).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(project)
    db.commit()
    return {"message": "Project deleted successfully"}
