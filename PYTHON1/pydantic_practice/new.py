
from pydantic import BaseModel, EmailStr, Field
class Address(BaseModel):
    city: str
    zip_code: str

class Student(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(default=18)
    address: Address

name=input("Enter student name:")
email=input("Enter email:")
age=int(input("Enter age:"))
city=input("Enter city:")
zip_code=input("Enter zip code:")

data={
    "name":name,
    "email":email,
    "age":age,
    "address":{
        "city":city,
        "zip_code":zip_code
    }
}

student = Student(**data)
print("\nStudent Details:")
print(student.model_dump())
