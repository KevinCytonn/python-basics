students = {"Alice": 85, "Bob": 62, "Charlie": 90, "Diana": 45}

# Get names of students who passed (>= 60)
passed = [name for name, grade in students.items() if grade >= 60]

# Get grades squared (for fun math processing)
squared_grades = [grade*grade for grade in students.values()]

print("Students who passed:", passed)
print("Squared grades:", squared_grades)
