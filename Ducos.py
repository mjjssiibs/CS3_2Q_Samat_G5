''' Ducos, Janine Chrisha M. '''
from Fullante import Student
from Sibal import Attendance

attendance = Attendance()

while True:
    print("\n================================")
    print("   STUDENT ATTENDANCE SYSTEM")
    print("================================")
    print("[1] Add Student")
    print("[2] Search Student")
    print("[3] Display All Students")
    print("[4] Remove Student")
    print("[5] Count Students")
    print("[6] Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- ADD STUDENT ---")

        name = input("Enter student name: ")
        section = input("Enter section: ")
        batch = input("Enter batch: ")
        age = input("Enter age: ")
        grade = input("Enter grade: ")

        student = Student(name, section, batch, age, grade)
        attendance.add(student)

        print("Student successfully added!")

    elif choice == "2":
        print("\n--- SEARCH STUDENT ---")

        name = input("Enter student name: ")
        student = attendance.getByName(name)

        if student is not None:
            print("\nStudent found!")
            print(student)
            print("Batch:", student.batch)
            print("Age:", student.age)
            print("Grade:", student.grade)
        else:
            print("Student not found.")

    elif choice == "3":
        print("\n--- ALL STUDENTS ---")

        students = attendance.getAll()

        if len(students) == 0:
            print("No students in the list.")
        else:
            for student in students:
                print(student)

    elif choice == "4":
        print("\n--- REMOVE STUDENT ---")

        name = input("Enter student name: ")

        if attendance.removeByName(name):
            print("Student successfully removed!")
        else:
            print("Student not found.")

    elif choice == "5":
        print("\n--- STUDENT COUNT ---")
        print("Total students:", attendance.count())

    elif choice == "6":
        print("Thank you for using Student Attendance System!")
        break

    else:
        print("Invalid choice. Please try again.")
