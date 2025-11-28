students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    grade = input("Enter grade: ")

    students.append({
        "name": name,
        "roll": roll,
        "grade": grade
    })
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found.\n")
        return

    print("\n=== Student List ===")
    for idx, s in enumerate(students, start=1):
        print(f"{idx}. {s['name']} | Roll: {s['roll']} | Grade: {s['grade']}")
    print()

def delete_student():
    roll = input("Enter roll number to delete: ")
    for s in students:
        if s['roll'] == roll:
            students.remove(s)
            print("Student deleted successfully!\n")
            return
    print("Student not found.\n")

def main():
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            delete_student()
        elif choice == '4':
            print("Exiting program...")
            break
        else:
            print("Invalid option!\n")

if __name__ == "__main__":
    main()
