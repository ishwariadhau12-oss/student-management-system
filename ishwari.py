students = []

def add():
    print("\n--- Add New Student ---")

    name = input("Enter Student Name: ")
    address = input("Enter Address: ")
    contact = input("Enter Contact Number: ")
    student_class = input("Enter Class: ")

    student = {
        "name": name,
        "address": address,
        "contact": contact,
        "class": student_class
    }

    students.append(student)
    print("Student added successfully!")


def update():
    print("\n--- Update Student ---")
    name = input("Enter Student Name: ")

    for s in students:
        if s["name"] == name:
            s["name"] = input("Enter New Name: ")
            s["address"] = input("Enter New Address: ")
            s["contact"] = input("Enter New Contact Number: ")
            s["class"] = input("Enter New Class: ")

            print("Student updated successfully!")
            return

    print("Student not found!")


def view():
    print("\n--- Student Details ---")

    if len(students) == 0:
        print("No student records found!")
    else:
        for s in students:
            print("----------------------")
            print("Name:", s["name"])
            print("Address:", s["address"])
            print("Contact Number:", s["contact"])
            print("Class:", s["class"])


def delete():
    print("\n--- Delete Student ---")
    name = input("Enter Student Name: ")

    for s in students:
        if s["name"] == name:
            students.remove(s)
            print("Student deleted successfully!")
            return

    print("Student not found!")


def menu():
    while True:
        print("\n===== WELCOME TO STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add New Student")
        print("2. Update Student")
        print("3. View Students")
        print("4. Delete Student")
        print("5. Exit")

        ch = input("Enter your choice (1 to 5): ")

        if ch == "1":
            add()

        elif ch == "2":
            update()

        elif ch == "3":
            view()

        elif ch == "4":
            delete()

        elif ch == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Please enter a valid choice!")


menu()
