
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student model
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float

# Empty list to store students
students = []


# CREATE - Add student
@app.post("/students/")
async def create_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"error": "Student already exists"}

    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }


# READ - Get all students
@app.get("/students/")
async def read_students():
    return students


# READ - Get student by roll number
@app.get("/students/{roll_no}")
async def get_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s

    return {"error": "Student not found"}


# UPDATE - Update student
@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            students[i] = student
            return {
                "message": "Student updated successfully",
                "student": student
            }

    return {"error": "Student not found"}


# DELETE - Delete student
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            deleted_student = students.pop(i)
            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    return {"error": "Student not found"}
