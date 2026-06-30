# Student Management System

students = []

def header():
    print("\n" + "=" * 40)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)


def menu():
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")



def add_student():
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID: ").strip()

    # Check duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("\n❌ Student ID already exists!")
            return

    # Name Validation
    name = input("Enter Name: ").strip().upper()
    if name == "":
        print("\n❌ Name cannot be empty!")
        return

    # Age Validation
    age = input("Enter Age: ").strip()
    if not age.isdigit():
        print("\n❌ Age must be a valid number!")
        return
    age = int(age)

    # Department Validation
    department = input("Enter Department: ").strip().upper()
    if department == "":
        print("\n❌ Department cannot be empty!")
        return

    # Marks Validation
    marks = input("Enter Marks: ").strip()
    if not marks.isdigit():
        print("\n❌ Marks must be a valid number!")
        return

    marks = int(marks)

    if marks < 0 or marks > 100:
        print("\n❌ Marks must be between 0 and 100!")
        return

    # Store Student
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department,
        "marks": marks
    }

    students.append(student)

    print("\n✅ Student added successfully!")    



def view_students():
    print(f"\nTotal Students : {len(students)}")

    print("\n" + "=" * 72)
    print(f"{'ID':<10}{'NAME':<20}{'AGE':<10}{'DEPARTMENT':<15}{'MARKS':<10}")
    print("=" * 72)

    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print(f"{student['id']:<10}{student['name']:<20}{student['age']:<10}{student['department']:<15}{student['marks']:<10}")

    print("=" * 72)


def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!\n")
            print("=" * 72)
            print(f"{'ID':<10}{'NAME':<20}{'AGE':<10}{'DEPARTMENT':<15}{'MARKS':<10}")
            print("=" * 72)
            print(f"{student['id']:<10}{student['name']:<20}{student['age']:<10}{student['department']:<15}{student['marks']:<10}")
            print("=" * 72)
            return

    print("\n❌ Student not found!")

def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found! Enter new details.")

            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["department"] = input("Enter New Department: ")
            student["marks"] = input("Enter New Marks: ")

            print("\n✅ Student updated successfully!")
            return

    print("\n❌ Student not found!")


def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("\nStudent Found!")
            print(f"ID         : {student['id']}")
            print(f"Name       : {student['name']}")
            print(f"Department : {student['department']}")

            confirm = input("\nAre you sure you want to delete this student? (Y/N): ").strip().upper()

            if confirm == "Y":
                students.remove(student)
                print("\n✅ Student deleted successfully!")

            elif confirm == "N":
                print("\nDeletion cancelled.")

            else:
                print("\n❌ Invalid choice. Deletion cancelled.")

            return

    print("\n❌ Student not found!")

while True:
    header()
    menu()

    choice = input("\nEnter your choice: ")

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
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice! Please try again.")
