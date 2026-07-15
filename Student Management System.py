students = {}

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    students[roll_no] = name
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
    else:
        print("\nStudent List:")
        for roll, name in students.items():
            print(f"Roll No: {roll}, Name: {name}")

def delete_student():
    roll_no = input("Enter roll number to delete: ")
    if roll_no in students:
        del students[roll_no]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Exiting system...")
        break
    else:
        print("Invalid choice!")