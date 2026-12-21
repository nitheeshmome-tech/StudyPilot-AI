marks = [45, 90, 65, 30, 85, 70]

#ascending sort
result = sorted(marks)

#descending sort
result1= sorted(marks,reverse = True)

print(result)
print(result1)
print(marks)


subjects = ["Python", "Java", "AI"]
hours = [3, 2, 4]

d = dict(zip(subjects,hours))

print(d)



study = {
    "Python": 3,
    "Java": 2,
    "AI": 4
}

print(study.keys())
print(study.values())

for sub,val in study.items():
    print(sub,val)

print(study.get("C++",0))
print(study.update({"Java": 5}))