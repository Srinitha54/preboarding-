import json

# Read JSON file
with open("data.json", "r") as file:
    data = json.load(file)

# Filter only Python students
python_students = []

for person in data:
    if person["course"] == "Python":
        python_students.append(person)

# Print results
print("Students learning Python:\n")

for student in python_students:
    print(student)