from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sample data
students = [
    {
        "id": 1,
        "name": "Srinitha",
        "course": "Python"
    },
    {
        "id": 2,
        "name": "Ravi",
        "course": "React"
    },
    {
        "id": 3,
        "name": "Anu",
        "course": "AI"
    }
]

# GET endpoint
@app.get("/students")
def get_students():
    return students