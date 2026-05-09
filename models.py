from pydantic import BaseModel
class Product(BaseModel):
    id :int
    name:str
    description:str
    price:float
    quantity: int
 #jaise hi maine pydantic basemodel include kia uske baad mujhe constructor ki nee hi nhi hai this library includes automatically
   # def __init__(self, id: int, name: str ,description:str,price:float,quantity:int):
   #     self.id= id
   #     self.name = name 
   #     self.description = description
   #     self.price = price
   #     self.quantity = quantity
   
