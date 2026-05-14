from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Model
class Student(BaseModel):
    name: str
    age: int
    course: str

# Sample GET route
@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI App"
    }

# GET route
@app.get("/students")
def get_students():
    return [
        {
            "name": "Srinitha",
            "age": 21,
            "course": "Python"
        },
        {
            "name": "Ravi",
            "age": 19,
            "course": "Java"
        }
    ]

# POST route
@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student added successfully",
        "student": student
    }