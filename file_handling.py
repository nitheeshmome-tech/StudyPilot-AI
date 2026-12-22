"""
file = open("study.txt", "w")

file.write("Welcome to study pilot ai")
file.write("\nThis is a study tracker application")

file.close()

print("file created successfully")


with open("study.txt" , "r") as file:
    content = file.read()

print(content)

with open("study.txt", "a") as file:
    file.write("\nThis is an additional line added to the file.")

with open("study.txt" , "r") as file:
    content = file.read()

print(content)
"""
with open("subject.txt", "w") as file:
          file.write("Python")
          file.write("\nJava")
          file.write("\nAI")
          file.write("\nC++")

with open("study.txt", "r")as file:
       for lin in file:
              print(lin.strip())





          
