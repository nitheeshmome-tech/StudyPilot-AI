"""
student_name = "Praveen"
college = "Easwari Engineering College"
course = "CSE AI & ML"

print(student_name)
print(college)
print(course)

# data types
name = "parveen"  # string
age = 20  # integer
height = 5.8  # float
is_student = True  # boolean

# identifying the variable types
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

#example of calculating study hrs
name = input("Enter your name: ")
study_hrs = input("Enter your study hours: ")
study_hrs = float(study_hrs)

print("student name:", name)
print("study hours:", study_hrs)

print(type(name))
print(type(study_hrs))
"""


"""import calculator


print(calculator.add(4,5))
print(calculator.subtract(90,45))
print(calculator.multiply(23,23))
print(calculator.division(2445,23))


from calculator_package.calculator import add
result = add(4,5)
print(result)

import calculator_package.calculator as calc
result = calc.multiply(6,4)
print(result)


from calculator_package import calculator

print(calculator.add(10, 20))
print(calculator.subtract(10, 5))
print(calculator.multiply(4, 5))
print(calculator.division(20, 4))


class car:
    brand = "toyoto"
    model = "Fortuner"
    year = 2025

car1 = car()

print(car1.brand)
print(car1.model)
print(car1.year)


class Student:

    # Constructor
    def __init__(self, name, age, department, marks):
        self.name = name
        self.age = age
        self.department = department
        self.marks = marks

    # Method 1: Introduce student
    def introduce(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)

    # Method 2: Display marks
    def display_marks(self):
        print("Marks:", self.marks)

    # Method 3: Check result
    def check_result(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"


# Creating three objects
student1 = Student("Arjun", 18, "CSE", 85)
student2 = Student("Priya", 19, "IT", 92)
student3 = Student("Rahul", 18, "AIML", 35)


# Display student 1
print("----- STUDENT 1 -----")
student1.introduce()
student1.display_marks()
print("Result:", student1.check_result())

print()

# Display student 2
print("----- STUDENT 2 -----")
student2.introduce()
student2.display_marks()
print("Result:", student2.check_result())

print()

# Display student 3
print("----- STUDENT 3 -----")
student3.introduce()
student3.display_marks()
print("Result:", student3.check_result())


class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self,amount):
        self.balance+=amount

    def display_balance(self):
        print(self.account_holder)
        print(self.balance)


account1 = BankAccount("Arjun",5000)
account2 = BankAccount("Priya",8000)

account1.deposit(2000)
account2.deposit(3000)

print("\n Display Balance")

account1.display_balance()
account2.display_balance()


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:",self.name)
        print("Salary",self.salary)


class Developer(Employee):
    def __init__(self,name,salary,programming_language):
        super().__init__(name,salary)
        self.programming_language = programming_language

    def display_language(self):
        print(self.programming_language)


employee1 = Developer("Arjun",50000,"Python")
employee2 = Developer("Priya",60000,"Java")

employee1.display()
employee1.display_language()

employee2.display()
employee2.display_language()


class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance+=amount

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
            else:
                print("Insufficient balance!")
        else:
            print("Enter a valid amount!")

    def display_balance(self):
        print("Account holder:", self.account_holder)
        print("Balance:", self.__balance)

account1 = BankAccount("Arjun", 10000)

account1.display_balance()

account1.deposit(2000)
account1.withdraw(3000)

account1.display_balance()
"""

class Student:
    def __init__(self,name,age,department,marks):
        self.name = name
        self.age = age
        self.department = department
        self.__marks = marks

    def display_details(self):
        print("Name:",self.name)
        print("Age",self.age)
        print("Department:",self.department)

    def display_marks(self):
        print("Marks:",self.__marks)

    def update_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
        else:
            print("The marks entered are invalid")

    def check_result(self):
        if self.__marks >= 40:
            return "Pass"
        else:
            return "Fail"

    def calculate_grade(self):
        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 80:
            return "B"
        elif self.__marks >= 70:
            return "C"
        elif self.__marks >= 60:
            return "D"
        else:
            return "F"


# Creating student objects
student1 = Student("Arjun", 18, "CSE", 92)
student2 = Student("Priya", 19, "IT", 85)
student3 = Student("Rahul", 18, "AIML", 35)


# Display Student 1
print("===== STUDENT 1 =====")
student1.display_details()
student1.display_marks()
print("Result:", student1.check_result())
print("Grade:", student1.calculate_grade())

print()

# Display Student 2
print("===== STUDENT 2 =====")
student2.display_details()
student2.display_marks()
print("Result:", student2.check_result())
print("Grade:", student2.calculate_grade())

print()

# Display Student 3
print("===== STUDENT 3 =====")
student3.display_details()
student3.display_marks()
print("Result:", student3.check_result())
print("Grade:", student3.calculate_grade())