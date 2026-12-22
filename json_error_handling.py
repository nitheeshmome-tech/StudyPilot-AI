import json

try:
    with open ("student.json","r") as file:
        student = json.load(file)
    print(student)

except FileNotFoundError:
    print("File is not found error")

except json.JSONDecodeError:
    print("The Json file contains invalid data")

