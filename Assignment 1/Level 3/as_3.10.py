# Student Record Management System

FILE_NAME = "students.txt"

# Load Student Records From File
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                roll, name, marks = line.strip().split(",")

                student = {
                    "roll": int(roll),
                    "name": name,
                    "marks": float(marks)
                }

                students.append(student)

    except FileNotFoundError:
        pass

    return students


# Save Student Records To File
def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['roll']},{student['name']},{student['marks']}\n"
            )


# Add Student
def add_student(students):
    try:
        roll = int(input("Enter Roll Number: "))

        # Check For Duplicate Roll Number
        if any(s["roll"] == roll for s in students):
            print("Roll Number Already Exists!")
            return

        name = input("Enter Name: ").strip()

        if not name:
            print("Name Cannot Be Empty!")
            return

        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks Must Be Between 0 And 100!")
            return

        student = {
            "roll": roll,
            "name": name,
            "marks": marks
        }

        students.append(student)
        save_students(students)

        print("Student Added Successfully!")

    except ValueError:
        print("Invalid Input! Enter Valid Numbers.")


# Display All Students
def display_students(students):
    if not students:
        print("No Student Records Found!")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print(
            f"Roll: {student['roll']} | "
            f"Name: {student['name']} | "
            f"Marks: {student['marks']}"
        )


# Search Student
def search_student(students):
    try:
        roll = int(input("Enter Roll Number To Search: "))

        for student in students:
            if student["roll"] == roll:
                print("Student Found!")
                print(student)
                return

        print("Student Not Found!")

    except ValueError:
        print("Enter A Valid Roll Number!")


# Update Student
def update_student(students):
    try:
        roll = int(input("Enter Roll Number To Update: "))

        for student in students:
            if student["roll"] == roll:

                name = input("Enter New Name: ").strip()
                marks = float(input("Enter New Marks: "))

                if not name:
                    print("Name Cannot Be Empty!")
                    return

                if marks < 0 or marks > 100:
                    print("Invalid Marks!")
                    return

                student["name"] = name
                student["marks"] = marks

                save_students(students)

                print("Record Updated Successfully!")
                return

        print("Student Not Found!")

    except ValueError:
        print("Invalid Input!")


# Delete Student
def delete_student(students):
    try:
        roll = int(input("Enter Roll Number To Delete: "))

        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                save_students(students)

                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")

    except ValueError:
        print("Enter A Valid Roll Number!")


# Display Topper
def display_topper(students):
    if not students:
        print("No Records Available!")
        return

    topper = max(students, key=lambda s: s["marks"])

    print("\n----- CLASS TOPPER -----")
    print(topper)


# Display Students With Marks Above 75
def display_above_75(students):
    result = [s for s in students if s["marks"] > 75]

    print("\nStudents Scoring Above 75:")

    for student in result:
        print(student)


# Main Function
def main():

    students = load_students()

    while True:

        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Display Topper")
        print("7. Students Scoring Above 75")
        print("8. Exit")

        try:
            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                display_students(students)

            elif choice == 3:
                search_student(students)

            elif choice == 4:
                update_student(students)

            elif choice == 5:
                delete_student(students)

            elif choice == 6:
                display_topper(students)

            elif choice == 7:
                display_above_75(students)

            elif choice == 8:
                print("Exiting Application...")
                break

            else:
                print("Invalid Choice!")

        except ValueError:
            print("Please Enter A Number Between 1 And 8!")


# Program Execution
if __name__ == "__main__":
    main()

