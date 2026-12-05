# import typing

# def greet(user : str) -> str:
#     return user     

# print("User's name :",greet("Alice"))

# from pydantic import BaseModel, EmailStr
# from typing import Optional

# class User(BaseModel):
#     age : int
#     email : EmailStr
#     is_active : Optional[bool] = True

# user_data = {
#     "age" : "24",
#     "email" : "kartik@gmail.com",
#     "is_active" : "True"
# }

# user = User(**user_data)
# print(user .age)
# print(user.email)
# print(user.is_active)
# print(user.model_dump())

from pydantic import BaseModel,ValidationError
from typing import Optional

class User(BaseModel):
    id : int
    name :str
    is_active : bool = True

try:
    User(id = "abc", name = "Don")
except ValidationError as e:
    print(e)

