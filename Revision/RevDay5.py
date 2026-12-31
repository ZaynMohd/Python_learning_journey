students = []


# 1. Add Student
def add_student():

    while True:
        try:
            roll = int(input("Enter Roll Number: "))

            # Check duplicate roll number
            duplicate = False

            for student in students:
                if student["roll_no"] == roll:
                    duplicate = True
                    break

            if duplicate:
                print("Roll No already exists! Enter another number.")
                continue

            break

        except ValueError:
            print("Enter a valid Roll Number!")

    name = input("Enter Student Name: ")

    # Marks validation
    while True:
        try:
            marks = int(input("Enter Marks: "))

            if 0 <= marks <= 100:
                print("Valid Marks")
                break
            else:
                print("Invalid Marks! Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter valid numeric marks!")

    new_student = {
        "roll_no": roll,
        "name": name,
        "marks": marks
    }

    students.append(new_student)

    print("Student added successfully!")

def view_students():
    if not students:
        print("List is Empty!")
    else:
        for student in students:
            print(f"Roll No: {student['roll_no']}")
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
# view_students()

def search_students():
    search = int(input("Search with Roll no: "))
    found = False
    for student in students:
        if student["roll_no"] == search:                  #I did mistake here
            found = True
            print("Student Found")
            print(f"Roll No: {student['roll_no']}")       # Mistake - print using f
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
    if not found:
        print("Student not found")

# search_students()
def update_student():
    roll = int(input("Enter Roll Number to update: "))
    found = False
    for student in students:
        if student["roll_no"] == roll:
            found = True
            print("Student Found")
            student["name"] = input("Enter New Name: ")
            while True:
                try:
                    new_marks = int(input("Enter New Marks: "))
                    if 0 <= new_marks <= 100:
                        student["marks"] = new_marks
                        break
                    else:
                        print("Marks must be between 0 to 100")
                except ValueError:
                    print("Please enter a valid number")
            print("Student Updated successfully!")
            break
    if not found:
        print("Student not found")

def delete_student():
    roll = int(input("Enter a roll number to delete: "))
    found = False
    for student in students:
        if student["roll_no"] == roll:
            found = True
            students.remove(student)
            print("Student deleted successfully!")
            break
        if not found:
            print("Student not Found..")

def find_topper():
    if not students:
        print("No students available")
        return
    topper = max(students,key=lambda student: student["marks"])
    print("Class Topper:")
    print(f"Name: {topper['name']}")
    print(f"Roll No: {topper['roll_no']}")
    print(f"Marks: {topper['marks']}")

def class_average():
    if not students:
        print("Student not found")
        return
    total = sum(student["marks"] for student in students)
    average = total / len(students)
    print(f"class Average: {average:.2f}")

def menu():
    print("\n=========== Student Management System ===========")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Class Average")
    print("8. Exit")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
               add_student()
            elif choice == 2:
               view_students()
            elif choice == 3:
               search_students()
            elif choice == 4:
                update_student()
            elif choice == 5:
                delete_student()
            elif choice == 6:
                find_topper()
            elif choice == 7:
                class_average()
            elif choice == 8:
                print("Exiting Student Management system...")
                break
            else:
                print("Invalid choice")
        except ValueError:
            print("Please enter a valid number")

menu()