from pydantic import BaseModel

class Address(BaseModel):
    city : str
    code : int

class Customer(BaseModel):
    name : str
    address : Address

data = {
    "name" : "KP", 
    "address" : {"city" : "Mumbai","code" : 400001}
}

customer = Customer(**data)
print(customer.address.city)