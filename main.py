import utils.transport
import utils.session
import json
import os

FILE_NAME = "students.json"
students = []


def load_students():
    global students

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                students = json.load(file)

            if not isinstance(students, list):
                students = []
                print("Warning: Invalid student data format.")

        except (json.JSONDecodeError, OSError):
            students = []
            print("Warning: Could not load student records.")


def save_students():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
    except OSError:
        print("Error: Could not save student records.")


def add_student():
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID: ").strip()

    # Check for duplicate IDs
    for student in students:
        if student["id"] == student_id:
            print("Error: Student ID already exists.")
            return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    email = input("Enter Email: ").strip()
    gpa = input("Enter GPA (0-4): ").strip()

    # Validate input
    if not student_id or not name or not age or not email or not gpa:
        print("Error: All fields are required.")
        return

    if not age.isdigit() or int(age) <= 0:
        print("Error: Age must be a positive number.")
        return

    if "@" not in email or "." not in email:
        print("Error: Please enter a valid email.")
        return

    try:
        gpa = float(gpa)
        if not 0 <= gpa <= 4:
            print("Error: GPA must be between 0 and 4.")
            return
    except ValueError:
        print("Error: GPA must be a number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": int(age),
        "email": email,
        "gpa": gpa
    }

    students.append(student)
    save_students()
    print("Student added successfully!")


def view_students():
    print("\n--- All Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("-" * 35)
        print(f"Student ID: {student['id']}")
        print(f"Name:      {student['name']}")
        print(f"Age:       {student['age']}")
        print(f"Email:     {student['email']}")
        print(f"GPA:       {student['gpa']:.2f}")

    print("-" * 35)
    print(f"Total students: {len(students)}")


def search_student():
    print("\n--- Search Student ---")

    query = input("Enter Student ID or Name: ").strip().lower()

    if not query:
        print("Please enter an ID or name.")
        return

    found_students = [
        student for student in students
        if query in student["id"].lower()
        or query in student["name"].lower()
    ]

    if found_students:
        for student in found_students:
            print("-" * 35)
            print(f"Student ID: {student['id']}")
            print(f"Name:      {student['name']}")
            print(f"Age:       {student['age']}")
            print(f"Email:     {student['email']}")
            print(f"GPA:       {student['gpa']:.2f}")
        print("-" * 35)
    else:
        print("No matching student found.")



def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("Leave a field blank to keep its current value.")

            name = input(f"Name ({student['name']}): ").strip()
            age = input(f"Age ({student['age']}): ").strip()
            email = input(f"Email ({student['email']}): ").strip()
            gpa = input(f"GPA ({student['gpa']}): ").strip()

            # Validate all new values before changing the record
            if age and (not age.isdigit() or int(age) <= 0):
                print("Invalid age. Update cancelled.")
                return

            if email and ("@" not in email or "." not in email):
                print("Invalid email. Update cancelled.")
                return

            if gpa:
                try:
                    new_gpa = float(gpa)
                    if not 0 <= new_gpa <= 4:
                        print("GPA must be between 0 and 4. Update cancelled.")
                        return
                except ValueError:
                    print("Invalid GPA. Update cancelled.")
                    return

            # Apply changes after validation
            if name:
                student["name"] = name
            if age:
                student["age"] = int(age)
            if email:
                student["email"] = email
            if gpa:
                student["gpa"] = new_gpa

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")



def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print(f"Student found: {student['name']}")

            confirm = input("Are you sure you want to delete this student? (y/n): ").strip().lower()

            if confirm == "y":
                students.remove(student)
                save_students()
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Student not found.")


def main():
    while True:
        print("\n" + "=" * 35)
        print("  STUDENT RECORD MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    load_students()
    main()
