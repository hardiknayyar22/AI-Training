from fastapi import HTTPException
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from models import Customer, Order

def save_changes(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Duplicate record or database conflict")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error")

def create_customer(db, data):
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Customer(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def get_customer(db, item_id):
    item = db.query(Customer).filter(Customer.customer_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return item

def get_customers(db):
    return db.query(Customer).all()

def update_customer(db, item_id, data):
    item = get_customer(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_customer(db, item_id):
    item = get_customer(db, item_id)
    if item.orders:
        raise HTTPException(status_code=409, detail="Customer has orders and cannot be deleted")
    db.delete(item)
    save_changes(db)
    return {"message": "Customer deleted"}

def create_order(db, data):
    customer = get_customer(db, data.customer_id)
    if customer.status != "Active":
        raise HTTPException(status_code=400, detail="Customer is inactive")
    if data.payment_method not in ["Card", "UPI"]:
        raise HTTPException(status_code=400, detail="Payment method must be Card or UPI")
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Order(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def get_order(db, item_id):
    item = db.query(Order).filter(Order.order_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return item

def get_orders(db):
    return db.query(Order).all()

def update_order(db, item_id, data):
    item = get_order(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("payment_method") not in [None, "Card", "UPI"]:
        raise HTTPException(status_code=400, detail="Payment method must be Card or UPI")
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    if "customer_id" in values:
        customer = get_customer(db, values["customer_id"])
        if customer.status != "Active":
            raise HTTPException(status_code=400, detail="Customer is inactive")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_order(db, item_id):
    item = get_order(db, item_id)
    db.delete(item)
    save_changes(db)
    return {"message": "Order deleted"}

def search_orders(db, minimum, maximum):
    if minimum > maximum:
        raise HTTPException(status_code=400, detail="Minimum amount cannot exceed maximum amount")
    return db.query(Order).filter(Order.order_amount >= minimum, Order.order_amount <= maximum).all()

def filter_orders(db, customer_id, status):
    if status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    return db.query(Order).filter(Order.customer_id == customer_id, Order.status == status).all()

def customer_summary(db, item_id):
    get_customer(db, item_id)
    result = db.query(func.count(Order.order_id), func.sum(Order.order_amount), func.avg(Order.order_amount), func.min(Order.order_amount), func.max(Order.order_amount)).filter(Order.customer_id == item_id).first()
    return {"customer_id": item_id, "count": result[0], "total": float(result[1] or 0), "average": float(result[2]) if result[2] is not None else None, "minimum": float(result[3]) if result[3] is not None else None, "maximum": float(result[4]) if result[4] is not None else None}

def top_orders(db, limit):
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")
    return db.query(Order).order_by(Order.order_amount.desc(), Order.order_id.asc()).limit(limit).all()
