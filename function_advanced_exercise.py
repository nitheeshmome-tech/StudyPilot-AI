#exercise 1
def guest(name = "Guest"):
    print("Welcome",name)

guest()

#exercise 2
def add_numbers(a,b):
    return a + b

def subtract_numbers(a,b):
    return a - b

def multiply_numbers(a,b):
    return a * b

def divide_numbers(a,b):
    if b != 0:
        return a / b
    else:
        print("Divison by zero is not possible")


add_numbers(10,20)
subtract_numbers(10,20)
multiply_numbers(10,20)
divide_numbers(10,20)



