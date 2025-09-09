grades = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78
}

# Add a new student
grades["Diana"] = 88

# Update a grade
grades["Alice"] = 90

# Remove a student
grades.pop("Charlie")

# Loop through students
print("--- Gradebook ---")
for name, score in grades.items():
    print(f"{name}: {score}")

# Check if student exists
student_name = "Bob"
if student_name in grades:
    print(f"{student_name}'s grade is {grades[student_name]}")
