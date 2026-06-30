from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students = []


class StudentsSchema(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str


@app.post("/student")
def create_students(student: StudentsSchema):
    is_found = True
    for items in students:
        if items["email"] == student.email:
            is_found = False
            break
    if is_found == False:
        return {"message": "email bị trùng"}
    new_student = {
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "course": student.course,
        "phone": student.phone,
    }

    students.append(new_student)
    return {"message": "Thêm sinh viên thành công", "Data": students}


@app.get("/student_all")
def get_students():
    return students