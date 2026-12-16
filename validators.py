import re


def validate_student(name, age, gender, course, email, phone):
    if not name.strip():
        raise ValueError("Student name is required.")
    if not isinstance(age, int) or not 3 <= age <= 100:
        raise ValueError("Age must be a whole number between 3 and 100.")
    if not gender.strip():
        raise ValueError("Gender is required.")
    if not course.strip():
        raise ValueError("Course is required.")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        raise ValueError("Enter a valid email address.")
    if not re.fullmatch(r"[0-9+\-\s()]{7,20}", phone.strip()):
        raise ValueError("Enter a valid phone number (7–20 characters).")
