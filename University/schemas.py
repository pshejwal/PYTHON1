
from pydantic import BaseModel, EmailStr
from typing import Optional


class StudentCreate(BaseModel):
    FirstName: str
    LastName: str
    Email: EmailStr
    Department: Optional[str] = None
    Age: Optional[int] = None


class StudentResponse(StudentCreate):
    StudentID: int

    class Config:
        from_attributes = True
