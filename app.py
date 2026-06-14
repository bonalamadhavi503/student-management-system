import json
import os

FILE_NAME = "students.json"

# Load data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

students = load_data()

# Add student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    dept = input("Enter department: ")

    students.append({
        "name": name,
        "roll": roll,
        "dept": dept
    })

    save_data(students)
    print("Student added successfully!")

# View students
def view_students():
    if not students:
        print("No students found!")
        return

    for i, s in enumerate(students, start=1):
        print(f"{i}. {s['name']} | {s['roll']} | {s['dept']}")

# Search student
def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("Found:", s)
            return

    print("Student not found!")

# Delete student
def delete_student():
    roll = input("Enter roll number to delete: ")

    global students
    students = [s for s in students if s["roll"] != roll]

    save_data(students)
    print("Student deleted!")

# Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")