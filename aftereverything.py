from fastapi import Depends,FastAPI
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session 

app = FastAPI()
database_models.Base.metadata.create_all(bind= engine)

@app.get("/")
def greet():
    return "welcome to saurabh trac"
    #print("welcome to saurabh trac") 
#greet()
products = [
Product(id=1,name ="phone",description="budget phone",price=99,quantity=50),
Product(id=2,name ="laptop",description="powerful laptop",price=999,quantity=30),
Product(id=3,name ="pen",description="A blue ink pen",price=1.99,quantity=100),
Product(id=4,name ="table",description="A wooden Table",price=560,quantity=20),
]
def get_db():
    db = session() #creating
    try:
        yield db #waiting for the use 
    finally:
        db.close() #and we close the connection accordingly
def init_db():
    db = session()
    count = db.query(database_models.Product).count()
    if count == 0:
       for product in products:
           db.add(database_models.Product(**product.model_dump()))
        
       db.commit()
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products
    #db connection
    #query
    #db=SessionLocal()
    #db.query()


#@app.get("/product")
#def get_product_by_id():
#    return products[0]

#@app.get("/product/{id}")#we place id in curly bracket to make id as dynamic
#def get_product_by_id(id:int):
#  return products[id-1]
#for the condition like if there is different product id and on searching it not shows error bt some mssg so fr this do this 


#in these cases if uh search for product id 9 then it will return uh product not found

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in products:
        if product.id ==  id:
            return product
        
        return "product not found"
    
    #for adding product
@app.post("/product") #why we add / this befor product
def add_product(product: Product):
    products.append(product)
    return product
@app.put("/product")
def update_product(id:int,product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "product added successfully"
    return "no product found"    
    
@app.delete("/product")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "product deleted"
    return "product not found"    
    