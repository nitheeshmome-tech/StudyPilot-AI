import json

# Function to collect student information
def get_student_data():

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    subjects = []

    for i in range(3):
        subject = input(f"Enter subject {i + 1}: ")
        subjects.append(subject)

    study_hours = float(input("Enter daily study hours: "))

    student = {
        "name": name,
        "age": age,
        "subjects": subjects,
        "study_hours": study_hours
    }

    return student


# Function to save information
def save_student_data(student):

    with open("student_data.json", "w") as file:
        json.dump(student, file, indent=4)

    print("Student information saved!")


# Function to read information
def read_student_data():

    try:
        with open("student_data.json", "r") as file:
            student = json.load(file)

        return student

    except FileNotFoundError:
        print("Student information not found!")
        return None

    except json.JSONDecodeError:
        print("Invalid JSON information!")
        return None


# Main program
student = get_student_data()

save_student_data(student)

data = read_student_data()

if data is not None:

    print("\n--- STUDENT REPORT ---")

    print("Name:", data["name"])
    print("Age:", data["age"])
    print("Subjects:", data["subjects"])
    print("Daily Study Hours:", data["study_hours"])

    def update_study_hours():

        try:
            with open("student_data.json", "r") as file:
                student = json.load(file)

            new_hours = float(input("Enter updated study hours: "))

            student["study_hours"] = new_hours

            with open("student_data.json", "w") as file:
                json.dump(student, file, indent=4)

            print("Study hours updated successfully!")

        except FileNotFoundError:
            print("Student information not found!")

        except json.JSONDecodeError:
            print("Invalid JSON information!")

        except ValueError:
            print("Please enter a valid number!")

    update_study_hours()