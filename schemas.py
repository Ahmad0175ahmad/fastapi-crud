from pydantic import BaseModel
from typing import Optional
class UserCreate(BaseModel):
    name:str
    email:str
    age:int

class UserResponse(UserCreate):
    id:int

    class Config:
         from_attributes = True

class UserUpdate(BaseModel):
    name : Optional[str] =None
    email : Optional[str]=None
    age : Optional[str]=None

