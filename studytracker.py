def get_student_name():
    name = input("Enter your name: ")
    return name


def collect_study_hours():
    study_hours = []

    for day in range(1, 8):
        hours = float(input(f"Enter study hours for day {day}: "))
        study_hours.append(hours)

    return study_hours


def calculate_total(hours):
    return sum(hours)


def calculate_average(hours):
    return sum(hours) / len(hours)


def evaluate_progress(total):
    if total >= 35:
        return "Excellent consistency!"
    elif total >= 20:
        return "Good progress!"
    else:
        return "Try to build a consistent routine."


student = get_student_name()
hours = collect_study_hours()

total = calculate_total(hours)
average = calculate_average(hours)
feedback = evaluate_progress(total)

print("\n--- Weekly Study Report ---")
print("Student:", student)
print("Daily hours:", hours)
print("Total hours:", total)
print("Average hours:", round(average, 2))
print("Feedback:", feedback)