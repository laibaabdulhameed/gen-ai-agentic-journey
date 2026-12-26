"""
Student Management System

A menu-driven program that keeps student records while it runs.
Each student has a unique roll number, a name and marks
(0 to 100) for 3 subjects.

Menu options:
    1. Add a student
    2. View all students with average and grade
    3. Search a student by roll number
    4. Update a student's marks
    5. Delete a student
    6. Show the class topper
    7. Exit

Grades (based on average):
    90+ A+, 80+ A, 70+ B, 60+ C, 50+ D, below 50 Fail
"""
students = {}

def calculate_grade(marks):
    for limit, grade in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if marks >= limit:
            return grade
    return "Fail"

def get_marks():
    marks = []
    while len(marks) < 3:
        try:
            mark = float(input(f"Marks for subject {len(marks) + 1}: "))
        except ValueError:
            print("Enter a number.")
            continue
        if 0 <= mark <= 100:
            marks.append(mark)
        else:
            print("Marks must be 0 to 100.")
    return marks

def get_average(roll):
    marks = students[roll]["marks"]
    return sum(marks) / len(marks)

def show_student(roll):
    average = get_average(roll)
    print(f"{roll}: {students[roll]['name']}, "
          f"Average: {average:.2f}, Grade: {calculate_grade(average)}")

def find_roll():
    roll = input("Roll number: ").strip()
    if roll in students:
        return roll
    print("Roll number not found.")
    return None

def add_student():
    roll = input("Roll number: ").strip()
    if not roll:
        print("Roll number can't be empty.")
        return
    if roll in students:
        print("Roll number already exists.")
        return

    name = ""
    while not name:
        name = input("Name: ").strip().title()

    students[roll] = {"name": name, "marks": get_marks()}
    print("Student added.")

def view_students():
    if not students:
        print("No students yet.")
    for roll in students:
        show_student(roll)

def search_student():
    roll = find_roll()
    if roll:
        show_student(roll)

def update_marks():
    roll = find_roll()
    if roll:
        students[roll]["marks"] = get_marks()
        print("Marks updated.")

def delete_student():
    roll = find_roll()
    if roll:
        del students[roll]
        print("Student deleted.")

def show_topper():
    if not students:
        print("No students yet.")
        return
    show_student(max(students, key=get_average))

actions = {
    "1": add_student,
    "2": view_students,
    "3": search_student,
    "4": update_marks,
    "5": delete_student,
    "6": show_topper,
}

while True:
    print("\n1. Add  2. View all  3. Search  4. Update marks")
    print("5. Delete  6. Topper  7. Exit")
    choice = input("Choose (1-7): ").strip()

    if choice == "7":
        break
    elif choice in actions:
        actions[choice]()
    else:
        print("Invalid option.")