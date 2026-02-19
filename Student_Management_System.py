students = []

def add_student():
    student_id = input("Enter Student_ID:")
    name = input("Enter Student Name:")
    age = int(input("Enter Student Age:"))
    course = input("Student Course:")

    student = {
        "id" : student_id,
        "name" : name,
        "age" : age,
        "course" : course
    }

    students.append(student)
    print("Student added Successfully")

def view_students():
    if not students:
        print("NO Students Found")
        return
    
    for student in students:
        print("-" * 30)
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:",student["course"])

def search_student():
    search_id = input("Enter Student ID:")

    for student in students:
        if student["id"] == search_id:
            print("Student Found")
            print(student)
            return
        
def update_student():
    search_id = input("Enter Student ID:")

    for student in students:
        if student["id"] == search_id:
            student["name"] = input("Enter new name:")
            student["age"] = input("Enter new age:")
            student["course"] = input("Enter new course:")
            print("Student Updated")
            return
        
    print("Student not found")

def delete_student():
    search_id = input("Enter Student ID:")

    for student in students:
        if student["id"] == search_id:
            students.remove(student)
            print("Students Removed")
            return
        
def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Student")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an Option:")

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
            print("Exiting Program")
        break
    
menu()
