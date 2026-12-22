import os

filename = "study.txt"

if os.path.exists(filename):
    print("Your study file is available.")
else:
    print("Your study file is missing.")