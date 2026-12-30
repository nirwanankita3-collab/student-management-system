class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)


students = [
    Student(101, "Ankita", 21, 90),
    Student(102, "Rahul", 22, 85),
    Student(103, "Priya", 20, 95)
]


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        marks = int(input("Enter Marks: "))

        s = Student(student_id, name, age, marks)
        students.append(s)

        print("Student added successfully!")

    # Display Students
    elif choice == "2":
        if len(students) == 0:
            print("No students available")
        else:
            for student in students:
                student.display()
                print("----------------")

    # Search Student
    elif choice == "3":
        search_id = int(input("Enter Student ID to search: "))
        found = False

        for student in students:
            if student.student_id == search_id:
                student.display()
                found = True
                break

        if not found:
            print("Student not found")

    # Update Student
    elif choice == "4":
        update_id = int(input("Enter Student ID to update: "))
        found = False

        for student in students:
            if student.student_id == update_id:
                new_marks = int(input("Enter new marks: "))
                student.marks = new_marks
                print("Marks updated successfully!")
                student.display()
                found = True
                break

        if not found:
            print("Student not found")

    # Delete Student
    elif choice == "5":
        delete_id = int(input("Enter Student ID to delete: "))
        found = False

        for student in students:
            if student.student_id == delete_id:
                students.remove(student)
                print("Student deleted successfully!")
                found = True
                break

        if not found:
            print("Student not found")

    # Calculate Average
    elif choice == "6":
        if len(students) > 0:
            total = 0

            for student in students:
                total += student.marks

            average = total / len(students)
            print("Average Marks:", average)
        else:
            print("No students available")

    # Exit
    elif choice == "7":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")