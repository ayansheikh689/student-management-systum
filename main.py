from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from crud import add_student_db as add_student_db, get_students, get_student, update_student as update_student_db, delete_student
from schemas import Student 

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/students")
def read_students():
    return get_students()

@app.get("/students/{student_id}")
def read_student(student_id: int):
    student = get_student(student_id)
    if student:
        return student
    return {"error": "Student not found"}

@app.post("/students")
def create_student(student: Student):
    return add_student_db(student.name, student.age, student.course)

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    return update_student_db(student_id, student.name, student.age, student.course)

@app.delete("/students/{student_id}")
def delete_student_route(student_id: int):
    return delete_student(student_id)
