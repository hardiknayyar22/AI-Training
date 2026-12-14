from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from models import Category, Product

def save_changes(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Duplicate record or database conflict")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error")

def get_category(db, item_id):
    item = db.query(Category).filter(Category.category_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return item

def get_product(db, item_id):
    item = db.query(Product).filter(Product.product_id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return item

def create_category(db, data):
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Category(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def get_categories(db):
    return db.query(Category).all()

def update_category(db, item_id, data):
    item = get_category(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_category(db, item_id):
    item = get_category(db, item_id)
    if item.products:
        raise HTTPException(status_code=409, detail="Category has products and cannot be deleted")
    db.delete(item)
    save_changes(db)
    return {"message": "Category deleted"}

def create_product(db, data):
    category = get_category(db, data.category_id)
    if category.status != "Active":
        raise HTTPException(status_code=400, detail="Products cannot be assigned to an inactive category")
    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = Product(**data.model_dump())
    db.add(item)
    save_changes(db)
    db.refresh(item)
    return item

def get_products(db):
    return db.query(Product).all()

def update_product(db, item_id, data):
    item = get_product(db, item_id)
    values = data.model_dump(exclude_unset=True)
    if values.get("status") not in [None, "Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    if "category_id" in values:
        category = get_category(db, values["category_id"])
        if category.status != "Active":
            raise HTTPException(status_code=400, detail="Category is inactive")
    for key, value in values.items():
        setattr(item, key, value)
    save_changes(db)
    db.refresh(item)
    return item

def delete_product(db, item_id):
    item = get_product(db, item_id)
    db.delete(item)
    save_changes(db)
    return {"message": "Product deleted"}
