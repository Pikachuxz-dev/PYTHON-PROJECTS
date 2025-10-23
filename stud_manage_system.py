

students = []


def add_student():
    print("\n ADD NEW STUDENT")
    print("───────────────────────────────")
    roll = input("Enter Roll Number: ").strip()

    for s in students:
        if s["roll"].lower() == roll.lower():
            print("Roll number already exists! Try again.")
            return

    name = input("Enter Student Name: ").strip()
    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects <= 0:
            print(" Number of subjects must be at least 1.")
            return
    except ValueError:
        print(" Invalid input! Please enter a number.")
        return

    marks = []
    for i in range(num_subjects):
        while True:
            try:
                mark = float(input(f"Enter marks for Subject {i+1}: "))
                if mark < 0 or mark > 100:
                    print(" Marks should be between 0 and 100!")
                    continue
                marks.append(mark)
                break
            except ValueError:
                print(" Please enter a valid number!")

    average = sum(marks) / num_subjects
    result = "Pass" if average >= 35 else "Fail"

    student = {
        "roll": roll.upper(),
        "name": name.title(),
        "marks": marks,
        "average": round(average, 2),
        "result": result
    }

    students.append(student)
    print(f"\n Student '{name.title()}' added successfully!")


def view_students():
    print("\n STUDENT RECORDS")
    print("───────────────────────────────")
    if not students:
        print(" No student records found.")
        return

    max_subjects = max(len(s["marks"]) for s in students) if students else 0

    header = f"{'Roll':<10}{'Name':<20}"
    for i in range(max_subjects):
        header += f"Sub{i+1:<6}"
    header += f"{'Average':<10}{'Result':<10}"
    print(header)
    print("─" * (10 + 20 + 6*max_subjects + 10 + 10))

    for s in students:
        row = f"{s['roll']:<10}{s['name']:<20}"
        # Add marks
        for mark in s["marks"]:
            row += f"{mark:<6}"
        # Fill empty subjects
        for _ in range(max_subjects - len(s["marks"])):
            row += f"{'-':<6}"
        row += f"{s['average']:<10}{s['result']:<10}"
        print(row)
    print("─" * (10 + 20 + 6*max_subjects + 10 + 10))


def search_student():
    print("\n SEARCH STUDENT")
    print("───────────────────────────────")
    query = input("Enter Roll Number or Name to search: ").strip().lower()
    found = False
    for s in students:
        if query == s["roll"].lower() or query in s["name"].lower():
            print("\n Student Found!")
            print("------------------------")
            print(f"Roll Number : {s['roll']}")
            print(f"Name        : {s['name']}")
            print(f"Marks       : {s['marks']}")
            print(f"Average     : {s['average']}")
            print(f"Result      : {s['result']}")
            found = True
    if not found:
        print(" No student matched the search query.")


def update_student():
    print("\n UPDATE STUDENT")
    print("───────────────────────────────")
    roll = input("Enter Roll Number to update: ").strip().upper()

    for s in students:
        if s["roll"] == roll:
            print(f"\nEditing student: {s['name']} ({s['roll']})")
            new_name = input("Enter new name (leave blank to keep same): ").strip()
            if new_name != "":
                s["name"] = new_name.title()

            update_marks = input("Do you want to update marks? (y/n): ").lower()
            if update_marks == "y":
                try:
                    n = int(input("Enter number of subjects: "))
                    if n <= 0:
                        print(" Number of subjects must be at least 1.")
                        return
                except ValueError:
                    print(" Invalid input! Please enter a number.")
                    return
                marks = []
                for i in range(n):
                    while True:
                        try:
                            mark = float(input(f"Enter marks for Subject {i+1}: "))
                            if mark < 0 or mark > 100:
                                print("Marks should be between 0 and 100!")
                                continue
                            marks.append(mark)
                            break
                        except ValueError:
                            print(" Please enter a valid number!")
                s["marks"] = marks
                s["average"] = round(sum(marks) / n, 2)
                s["result"] = "Pass" if s["average"] >= 35 else "Fail"
            print("\n Student record updated successfully!")
            return
    print(" Student not found.")


def delete_student():
    print("\n DELETE STUDENT")
    print("───────────────────────────────")
    roll = input("Enter Roll Number to delete: ").strip().upper()

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted successfully!")
            return
    print(" Student not found.")


def class_average():
    print("\n CLASS AVERAGE")
    print("───────────────────────────────")
    if not students:
        print("No students to calculate average.")
        return
    total = sum(s["average"] for s in students)
    class_avg = total / len(students)   
    print(f" Class Average Marks: {class_avg:.2f}")


def topper():
    print("\n CLASS TOPPER")
    print("───────────────────────────────")
    if not students:
        print(" No students in database.")
        return
    top = max(students, key=lambda s: s["average"])
    print(f" Topper: {top['name']} (Roll: {top['roll']})")
    print(f" Average Marks: {top['average']:.2f}")


def fail_list():
    print("\n FAIL LIST")
    print("───────────────────────────────")
    failed = [s for s in students if s["result"] == "Fail"]

    if not failed:
        print(" No failed students!")
        return

    print(f"{'Roll':<10}{'Name':<20}{'Average':<10}")
    print("────────────────────────────────────────────")
    for s in failed:
        print(f"{s['roll']:<10}{s['name']:<20}{s['average']:<10}")
    print("────────────────────────────────────────────")


def main_menu():
    while True:
        print("="*60)
        print("  WELCOME TO STUDENT MANAGEMENT SYSTEM")
        print("="*60)
        print("1️ Add Student")
        print("2️ View All Students")
        print("3️ Search Student")
        print("4️ Update Student")
        print("5️ Delete Student")
        print("6️ Compute Class Average")
        print("7️ Show Topper")
        print("8️ Show Fail List")
        print("9️ Exit")
        print("="*60)

        choice = input("Enter your choice (1-9): ").strip()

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
            class_average()
        elif choice == "7":
            topper()
        elif choice == "8":
            fail_list()
        elif choice == "9":
            print("Thank you for using Student Management System! Goodbye!\n")
            break
        else:
            print(" Invalid choice! Please enter a number between (1-9) ")

        print("="*60)
        input(" Press Enter to return to the main menu...")


main_menu()
