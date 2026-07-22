students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    dept = input("Enter Department: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Department": dept
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\nStudent Records")
        print("-" * 40)
        for s in students:
            print("Roll Number :", s["Roll"])
            print("Name        :", s["Name"])
            print("Age         :", s["Age"])
            print("Department  :", s["Department"])
            print("-" * 40)


def search_student():
    roll = input("Enter Roll Number to search: ")

    for s in students:
        if s["Roll"] == roll:
            print("\nStudent Found")
            print("Roll Number :", s["Roll"])
            print("Name        :", s["Name"])
            print("Age         :", s["Age"])
            print("Department  :", s["Department"])
            return

    print("Student not found.\n")


def update_student():
    roll = input("Enter Roll Number to update: ")

    for s in students:
        if s["Roll"] == roll:
            s["Name"] = input("Enter New Name: ")
            s["Age"] = input("Enter New Age: ")
            s["Department"] = input("Enter New Department: ")
            print("Student updated successfully!\n")
            return

    print("Student not found.\n")


def delete_student():
    roll = input("Enter Roll Number to delete: ")

    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


while True:
    print("\n------ Student Management System ------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Thank you for using Student Management System!")
        break
    else:
        print("Invalid choice! Please try again.")
