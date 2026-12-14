from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Literal
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "sqlite:///./missions.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class AstronautMission(Base):
    __tablename__ = "astronaut_missions"
    mission_id = Column(Integer, primary_key=True, index=True)
    astronaut_name = Column(String)
    mission_name = Column(String)
    destination = Column(String)
    mission_duration = Column(Integer)
    mission_status = Column(String, default="Planned")

Base.metadata.create_all(bind=engine)

class MissionCreate(BaseModel):
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int = Field(gt=0)
    mission_status: Literal["Planned", "Active", "Completed"] = "Planned"

class MissionUpdate(BaseModel):
    astronaut_name: Optional[str] = None
    mission_name: Optional[str] = None
    destination: Optional[str] = None
    mission_duration: Optional[int] = Field(default=None, gt=0)
    mission_status: Optional[Literal["Planned", "Active", "Completed"]] = None

app = FastAPI()

@app.post("/missions")
def create_mission(mission: MissionCreate, db: Session = Depends(get_db)):
    new_mission = AstronautMission(
        astronaut_name=mission.astronaut_name, mission_name=mission.mission_name,
        destination=mission.destination, mission_duration=mission.mission_duration,
        mission_status=mission.mission_status
    )
    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)
    return new_mission

@app.get("/missions")
def get_missions(db: Session = Depends(get_db)):
    return db.query(AstronautMission).all()

@app.get("/missions/active")
def get_active_missions(db: Session = Depends(get_db)):
    return db.query(AstronautMission).filter(
        AstronautMission.mission_status == "Active"
    ).all()

@app.get("/missions/{mission_id}")
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = db.query(AstronautMission).filter(
        AstronautMission.mission_id == mission_id
    ).first()
    if mission is None:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission

@app.put("/missions/{mission_id}")
def update_mission(mission_id: int, mission_data: MissionUpdate,
                   db: Session = Depends(get_db)):
    mission = db.query(AstronautMission).filter(
        AstronautMission.mission_id == mission_id
    ).first()
    if mission is None:
        raise HTTPException(status_code=404, detail="Mission not found")
    update_data = mission_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(mission, field, value)
    db.commit()
    db.refresh(mission)
    return mission

@app.delete("/missions/{mission_id}")
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = db.query(AstronautMission).filter(
        AstronautMission.mission_id == mission_id
    ).first()
    if mission is None:
        raise HTTPException(status_code=404, detail="Mission not found")
    db.delete(mission)
    db.commit()
    return {"message": "Mission deleted successfully"}
