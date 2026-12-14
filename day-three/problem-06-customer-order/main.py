import logging
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schemas import CustomerCreate, CustomerUpdate, CustomerResponse, OrderCreate, OrderUpdate, OrderResponse
import services

logging.basicConfig(filename="application.log", level=logging.INFO)
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Customer and Order Management API")

@app.post("/customers", response_model=CustomerResponse, status_code=201)
def add_customer(data: CustomerCreate, db: Session = Depends(get_db)):
    logging.info("Creating customer")
    return services.create_customer(db, data)

@app.get("/customers", response_model=list[CustomerResponse])
def list_customers(db: Session = Depends(get_db)):
    return services.get_customers(db)

@app.get("/customers/{customer_id}", response_model=CustomerResponse)
def customer_details(customer_id: int, db: Session = Depends(get_db)):
    return services.get_customer(db, customer_id)

@app.put("/customers/{customer_id}", response_model=CustomerResponse)
def edit_customer(customer_id: int, data: CustomerUpdate, db: Session = Depends(get_db)):
    return services.update_customer(db, customer_id, data)

@app.delete("/customers/{customer_id}")
def remove_customer(customer_id: int, db: Session = Depends(get_db)):
    return services.delete_customer(db, customer_id)

@app.get("/orders/search", response_model=list[OrderResponse])
def search_order_amount(min_amount: float, max_amount: float, db: Session = Depends(get_db)):
    return services.search_orders(db, min_amount, max_amount)

@app.get("/orders/filter", response_model=list[OrderResponse])
def filter_order(customer_id: int, status: str, db: Session = Depends(get_db)):
    return services.filter_orders(db, customer_id, status)

@app.get("/orders/top", response_model=list[OrderResponse])
def top_order(limit: int = 3, db: Session = Depends(get_db)):
    return services.top_orders(db, limit)

@app.post("/orders", response_model=OrderResponse, status_code=201)
def add_order(data: OrderCreate, db: Session = Depends(get_db)):
    logging.info("Creating order")
    return services.create_order(db, data)

@app.get("/orders", response_model=list[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    return services.get_orders(db)

@app.get("/orders/{order_id}", response_model=OrderResponse)
def order_details(order_id: int, db: Session = Depends(get_db)):
    return services.get_order(db, order_id)

@app.put("/orders/{order_id}", response_model=OrderResponse)
def edit_order(order_id: int, data: OrderUpdate, db: Session = Depends(get_db)):
    return services.update_order(db, order_id, data)

@app.delete("/orders/{order_id}")
def remove_order(order_id: int, db: Session = Depends(get_db)):
    return services.delete_order(db, order_id)

@app.get("/customers/{customer_id}/summary")
def get_customer_summary(customer_id: int, db: Session = Depends(get_db)):
    return services.customer_summary(db, customer_id)
