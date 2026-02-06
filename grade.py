students = {
    "Alice": 85,
    "Bob": 72,
    "Charlie": 90,
    "David": 66,
    "Eva": 58
}

print("Student Report")
print("----------------")

for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"

    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")
    print("----------------")
