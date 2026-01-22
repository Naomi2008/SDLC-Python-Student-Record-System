# Student Record Management System

students = []

def add_student():
    name = input("Enter name: ")
    matric = input("Enter matric number: ")
    score = input("Enter score: ")

    student = {
        "name": name,
        "matric": matric,
        "score": score
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No records found\n")
        return

    for s in students:
        print(f"Name: {s['name']} | Matric: {s['matric']} | Score: {s['score']}")
    print()


def delete_student():
    matric = input("Enter matric number to delete: ")

    for s in students:
        if s["matric"] == matric:
            students.remove(s)
            print("Student deleted\n")
            return

    print("Student not found\n")


def menu():
    while True:
        print("==== Student Record System ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            break
        else:
            print("Invalid choice\n")


menu()