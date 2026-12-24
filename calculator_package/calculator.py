def add(a,b):
    return a+b


def subtract (a,b):
    return a-b

def multiply(a,b):
    return a*b

def division(a,b):
    if b!=0:
        return a/b

    else:
        return "Division by zero is not possible"


x = add(4,5)
y = subtract(3,5)
z =multiply(23,4)
p = division(23,55)

print("Addidtion",x)
print("Subtraction",y)
print("Multiplication",z)
print("Division",p)


