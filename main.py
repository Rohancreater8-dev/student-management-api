from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

students = []


class Student(BaseModel):
    Id: int
    Name: str = Field(..., min_length=3)
    Age: int = Field(..., ge=18, le=30)
    Course: str


@app.post("/student", status_code=status.HTTP_201_CREATED)
def post_student(student: Student):
    students.append(student.dict())   # Pydantic v1 uses .dict()
    return student


@app.get("/student")
def get_students():
    return students


@app.get("/student/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["Id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@app.put("/student/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student["Id"] == student_id:
            students[index] = updated_student.dict()
            return students[index]

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["Id"] == student_id:
            deleted_student = students.pop(index)
            return {
                "message": "Student deleted successfully",
                "deleted_student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
