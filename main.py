from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session 
import os
from groq import Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY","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"))

app = FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:3000"],
                   allow_methods=["*"])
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

@app.get("/products/{id}")
def get_product_by_id(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id ==  id).first()
    if db_product:
        return db_product
        
    return "product not found"
    
    #for adding product
@app.post("/products") #why we add / this befor product
def add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product
@app.put("/products")
def update_product(id:int,product: Product,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id ==  id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.quantity = product.quantity
        db.commit()
        return "Product Updated"
    else:    
         return "no product found"    
    
@app.delete("/products")
def delete_product(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id ==  id).first()
    if db_product:
       db.delete(db_product)
       db.commit()
       return "Product deleted"
    else:    
        return "product not found"    
@app.get("/products/{id}/ai-describe")
def ai_describe(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id ==  id).first()
    
    if not db_product:
        return "Error product not found"
    response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{
        "role": "user",
        "content": f"Write a short 2 line product description for a shopping website. Product: {db_product.name}, Price: ${db_product.price}, Description: {db_product.description}"
    }]
)

    return {
    "product": db_product.name,
    "ai_description": response.choices[0].message.content
}

    return {"product":db_product.name
            ,"ai_description":response.text}
    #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