def get_student_name():
    name = input("Enter your name: ")
    return name


student = get_student_name()

print("Welcome to StudyPilot,", student)

def calculate_weekly_hrs(daily_hrs):
    weekly_hrs = daily_hrs * 7
    return weekly_hrs

daily_hrs = float(input("Enter your daily study hours: "))
result = calculate_weekly_hrs(daily_hrs)
print("Daily study hours:", daily_hrs)
print("Weekly study hours:", result)
