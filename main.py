from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_model
from sqlalchemy.orm import Session

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_model.base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to Homepage of Products"

products =[
    Product(id=1, name="Phone", description="Gaming Phone", price= 99, quantity= 10),
    Product(id=2, name="Table", description="Study Table", price= 199, quantity= 15),
    Product(id=3, name="Laptop", description="Laptop for Work", price=599, quantity=10),
    Product(id=4, name="Pen", description="Blue and Red ink pen", price=9.9, quantity=50)
]

def get_db():
    db= session()
     
    try:
        yield db
    finally:
        db.close()

def init_db():
    db= session()
    count=db.query(database_model.Product).count

    if count==0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

init_db()

@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_product= db.query(database_model.Product).all()
    return db_product 

@app.get("/products/{id}")
def get_product_by_id(id:int,db:Session = Depends(get_db)):
    db_product= db.query(database_model.Product).filter(database_model.Product.id == id).first()
    
    if db_product:
        return db_product
    return "Product Not found"

@app.post("/products")
def add_product(product:Product,db:Session = Depends(get_db) ):
    db_product = db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return db_product

@app.put("/products/{id}")
def update_product(id:int, product:Product,db:Session = Depends(get_db)):
    db_product= db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
    db.commit()
    return "Product updated"
    
@app.delete("/products/{id}")
def delete_product(id: int,db:Session = Depends(get_db)):
    db_product= db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    else:
        return "Product Not Found"