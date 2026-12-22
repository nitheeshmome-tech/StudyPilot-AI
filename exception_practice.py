try:
    number = int(input("enter a number:"))
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("Division by zero is invalid")
finally:
    print("Program finished")

try:
    with open("missing.txt","r") as file:
        content = file.read()
    print(content)

except FileNotFoundError:
    print("The file not found")






