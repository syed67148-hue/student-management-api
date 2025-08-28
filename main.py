from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    email: str

students = [
    Student(id=1, name="Haider", age=20, gender="Male", email="haider@example.com"),
    Student(id=2, name="Hussain", age=22, gender="Male", email="hussain@example.com"),
    Student(id=3, name="Maryum", age=21, gender="Female", email="maryum@example.com"),
    Student(id=4, name="Faraz", age=23, gender="Male", email="faraz@example.com"),
    Student(id=5, name="Hassan", age=24, gender="Male", email="hassan@example.com"),
    Student(id=6, name="Fatima", age=20, gender="Female", email="fatima@example.com"),
    Student(id=7, name="Faizan", age=22, gender="Male", email="faizan@example.com"),
    Student(id=8, name="Areeba", age=21, gender="Female", email="areeba@example.com"),
    Student(id=9, name="Gassan", age=23, gender="Male", email="gassan@example.com"),
    Student(id=10, name="Gharsan", age=22, gender="Male", email="gharsan@example.com"),
]

@app.get("/students")
def get_students():
    return {"students": students}

@app.get("/students/{student_id}")
def search_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    return {"message": "Student not found"}

@app.post("/students")
def add_student(student: Student):
    for student in students:
        if student.id == student.id:
            return {"message": "Student ID already exists"}
    students.append(student)
    return {"message": "Student added successfully", "student": student}

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for student in students:
        if student.id == student_id:
            student.name = updated_student.name
            student.age = updated_student.age
            student.gender = updated_student.gender
            student.email = updated_student.email
            return {"message": "Student updated successfully", "student": student}
    return {"message": "Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:       
        if student.id == student_id:   
            students.remove(student)   
            return {"message": "Student deleted successfully", "student": student}
    return {"message": "Student not found"}  
