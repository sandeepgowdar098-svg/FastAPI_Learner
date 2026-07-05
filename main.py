from fastapi import FastAPI 
from typing import Optional
from pydantic import BaseModel
app = FastAPI() 

@app.get("/")
def read_root():
    return {"Message": " Hello china"}

@app.get("/greet")
def greet():
    return {"Message": "Hello Baby"}

@app.get("/greet/")
def greet_name(name: str,age: Optional[int]= None):
    return {"Message":f"Hello {name}, you are {age} years old!"} 


class Student(BaseModel):
    name: str
    age:int
    gender: str
    roll_no: int


@app.post("/Create_student")
def create_student(student: Student):
    return{
    "name": student.name,
    "age": student.age,  
    "gender": student.gender, 
    "roll_no": student.roll_no   
}     