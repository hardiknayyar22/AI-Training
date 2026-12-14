import logging
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schemas import CategoryCreate, CategoryUpdate, CategoryResponse, ProductCreate, ProductUpdate, ProductResponse
import services

logging.basicConfig(filename="application.log", level=logging.INFO)
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Product and Category Management API")

@app.post("/categories", response_model=CategoryResponse, status_code=201)
def add_category(data: CategoryCreate, db: Session = Depends(get_db)):
    logging.info("Creating category")
    return services.create_category(db, data)

@app.get("/categories", response_model=list[CategoryResponse])
def list_categories(db: Session = Depends(get_db)):
    return services.get_categories(db)

@app.get("/categories/{category_id}", response_model=CategoryResponse)
def category_details(category_id: int, db: Session = Depends(get_db)):
    return services.get_category(db, category_id)

@app.put("/categories/{category_id}", response_model=CategoryResponse)
def edit_category(category_id: int, data: CategoryUpdate, db: Session = Depends(get_db)):
    return services.update_category(db, category_id, data)

@app.delete("/categories/{category_id}")
def remove_category(category_id: int, db: Session = Depends(get_db)):
    return services.delete_category(db, category_id)

@app.post("/products", response_model=ProductResponse, status_code=201)
def add_product(data: ProductCreate, db: Session = Depends(get_db)):
    logging.info("Creating product")
    return services.create_product(db, data)

@app.get("/products", response_model=list[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return services.get_products(db)

@app.get("/products/{product_id}", response_model=ProductResponse)
def product_details(product_id: int, db: Session = Depends(get_db)):
    return services.get_product(db, product_id)

@app.put("/products/{product_id}", response_model=ProductResponse)
def edit_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    return services.update_product(db, product_id, data)

@app.delete("/products/{product_id}")
def remove_product(product_id: int, db: Session = Depends(get_db)):
    return services.delete_product(db, product_id)
