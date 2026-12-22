import json

student ={
    "name" : "Alex",
    "age" : 18,
    "subjects" : ["Python", "Java" , "C++"],
    "study_hrs" : 5
}

with open("student.json","w") as file:
    json.dump(student,file,indent = 4)

print("Student info saved")


with open("student.json","r") as file:
    student = json.load(file)

student["age"] = 19
student["study hrs"] = 6
student["subjects"].append("Machine Learning")

with open("student.json","w") as file:
    json.dump(student,file,indent = 4)

print("student info updated")




