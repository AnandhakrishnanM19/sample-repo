from student import Student
from calculator import calculate_average

students = []

def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    marks = float(input("Enter student marks: "))

    student = Student(name, age, marks)
    students.append(student)

    print("Student added successfully!")


def display_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        student.display()


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Calculate Average")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            if students:
                average = calculate_average(
                    [s.marks for s in students]
                )
                print(f"Average Marks: {average:.2f}")
            else:
                print("No student data available.")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()