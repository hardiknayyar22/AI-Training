from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import Literal
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "sqlite:///./support_tickets.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class SupportTicket(Base):
    __tablename__ = "support_tickets"
    ticket_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String)
    issue_category = Column(String)
    description = Column(String)
    priority = Column(String)
    status = Column(String, default="Open")

Base.metadata.create_all(bind=engine)

class TicketCreate(BaseModel):
    employee_name: str
    issue_category: str
    description: str
    priority: Literal["Low", "Medium", "High"]

class TicketStatusUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved"]

app = FastAPI()

@app.post("/tickets")
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    new_ticket = SupportTicket(
        employee_name=ticket.employee_name, issue_category=ticket.issue_category,
        description=ticket.description, priority=ticket.priority, status="Open"
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket

@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):
    return db.query(SupportTicket).all()

@app.get("/tickets/high-priority")
def get_high_priority_tickets(db: Session = Depends(get_db)):
    return db.query(SupportTicket).filter(SupportTicket.priority == "High").all()

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

@app.put("/tickets/{ticket_id}")
def update_ticket_status(ticket_id: int, ticket_data: TicketStatusUpdate,
                         db: Session = Depends(get_db)):
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.status = ticket_data.status
    db.commit()
    db.refresh(ticket)
    return ticket

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db.delete(ticket)
    db.commit()
    return {"message": "Ticket deleted successfully"}
