from student_manager import StudentManager


def show_menu():
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Show student count")
    print("0. Exit")
    print("===============================================")


def get_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def run():
    manager = StudentManager()
    print("Welcome to Student Management System")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                name = get_required("Student name: ")
                age = int(get_required("Age: "))
                gender = get_required("Gender: ")
                course = get_required("Course: ")
                email = get_required("Email: ")
                phone = get_required("Phone: ")
                manager.add_student(name, age, gender, course, email, phone)
                print("Student added successfully.")

            elif choice == "2":
                students = manager.get_all_students()
                if not students:
                    print("No student records found.")
                else:
                    print_students(students)

            elif choice == "3":
                term = get_required("Enter student ID, name, or course: ")
                students = manager.search_students(term)
                if students:
                    print_students(students)
                else:
                    print("No matching students found.")

            elif choice == "4":
                student_id = int(get_required("Student ID to update: "))
                existing = manager.get_student(student_id)
                if not existing:
                    print("Student not found.")
                    continue
                print("Press Enter to keep the current value.")
                name = input(f"Name [{existing['name']}]: ").strip() or existing["name"]
                age_text = input(f"Age [{existing['age']}]: ").strip()
                age = int(age_text) if age_text else existing["age"]
                gender = input(f"Gender [{existing['gender']}]: ").strip() or existing["gender"]
                course = input(f"Course [{existing['course']}]: ").strip() or existing["course"]
                email = input(f"Email [{existing['email']}]: ").strip() or existing["email"]
                phone = input(f"Phone [{existing['phone']}]: ").strip() or existing["phone"]
                manager.update_student(student_id, name, age, gender, course, email, phone)
                print("Student updated successfully.")

            elif choice == "5":
                student_id = int(get_required("Student ID to delete: "))
                confirm = input("Are you sure? (y/n): ").strip().lower()
                if confirm == "y":
                    if manager.delete_student(student_id):
                        print("Student deleted successfully.")
                    else:
                        print("Student not found.")
                else:
                    print("Delete cancelled.")

            elif choice == "6":
                print(f"Total students: {manager.count_students()}")

            elif choice == "0":
                print("Thank you for using the system.")
                break
            else:
                print("Invalid choice. Please select a valid menu option.")

        except ValueError as error:
            print(f"Input error: {error}")
        except Exception as error:
            print(f"Something went wrong: {error}")


def print_students(students):
    print("\n" + "-" * 105)
    print(f"{'ID':<5} {'NAME':<22} {'AGE':<6} {'GENDER':<10} {'COURSE':<20} {'EMAIL':<25} {'PHONE':<15}")
    print("-" * 105)
    for student in students:
        print(
            f"{student['id']:<5} {student['name'][:21]:<22} "
            f"{student['age']:<6} {student['gender'][:9]:<10} "
            f"{student['course'][:19]:<20} {student['email'][:24]:<25} "
            f"{student['phone']:<15}"
        )
    print("-" * 105)


if __name__ == "__main__":
    run()
