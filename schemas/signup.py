from pydantic import BaseModel

#to create schema for signup page
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

