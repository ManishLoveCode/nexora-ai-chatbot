from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = 'xyz'
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5, description='A decimal value representing the cgpa of the student')

new_student = {'name': 'abc', 'email': 'abc@gmail.com', 'cgpa': 7}

# throwing error (Input should be a valid string)
# new_student = {'name': 24} 

student = Student(**new_student)
print(student)

student_dist = dict(student)
# student_dist = student.model_dump
print(student_dist['name'])

student_json = student.model_dump_json()
print('json formate data: ', student_json)