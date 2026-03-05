# Student Data Manager

def assign_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

def student_data_manager():
    students = {}

    # Taking input for 5 students
    for i in range(5):
        name = input(f"\nEnter name of student {i+1}: ")
        marks = float(input("Enter marks: "))
        students[name] = marks

    # Calculating class average
    total_marks = sum(students.values())
    average = total_marks / len(students)

    # Finding topper
    topper = max(students, key=students.get)
    highest_marks = students[topper]

    # Printing student details with grades
    print("\n--- Student Report ---")
    for name, marks in students.items():
        grade = assign_grade(marks)
        print(f"{name} → Marks: {marks}, Grade: {grade}")

    print("\n--- Class Summary ---")
    print(f"Class Average: {average:.2f}")
    print(f"Topper: {topper} (Marks: {highest_marks})")


# Run program
student_data_manager()