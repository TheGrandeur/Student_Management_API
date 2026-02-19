from fastapi import FastAPI, HTTPException
from models import Student, Professor
from database import student, professor
from typing import List, Optional

app = FastAPI(
    title="Student Management API",
    description="API for managing student records (CRUD operations)",
    version="1.0.0"
)

@app.get("/") #for fetch the data from the server | Homepage
def read_root():
    return {"message": "Hello FastAPI!"} 

@app.get("/about") #for about page
def about():
    return {"info": "This is my first API"}

@app.post("/students", response_model=Student) #for create the student record
def create_student(student_data: Student):
    student.append(student_data)
    return student_data

@app.get("/students", response_model=List[Student]) #for read the student record
def get_students():
    return student

@app.get("/students/{student_id}", response_model=Student) #for read the student record by id
def get_student(student_id: int):
    for s in student:
        if s.id == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")   

@app.put("/students/{student_id}", response_model=Student) #for update the student record by id
def update_student(student_id: int, student_data: Student):
    for index, s in enumerate(student):
        if s.id == student_id:
            student[index] = student_data
            return student_data
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}") #for delete the student record by id
def delete_student(student_id: int):
    for index, s in enumerate(student):
        if s.id == student_id:
            del student[index]
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    #updated_Student store the new request body data
    if student_id < 0 or student_id >= len(student):
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student[student_id] = updated_student

    return {
        "message": "Student updated successfully",
        "data": updated_student
    }

@app.post("/professors", response_model=Professor) #for create the professor record
def create_professor(professor_data: Professor):
    professor.append(professor_data)
    return professor_data

@app.get("/professors", response_model=List[Professor]) #for read the professor record
def get_professors():
    return professor

@app.get("/professors/{professor_id}", response_model=Professor) #for read the professor record by id
def get_professor(professor_id: int):
    for p in professor:
        if p.P_id == professor_id:
            return p
    raise HTTPException(status_code=404, detail="Professor not found")
