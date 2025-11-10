# services.py

class StudentService:
    def __init__(self):
        pass

    @staticmethod
    def validate_student_data(name, age, major, email, gpa):
        if not name or not isinstance(name, str):
            raise ValueError("Invalid name: Name cannot be empty and must be a string.")
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Invalid age: Age must be a positive integer.")
        if not major or not isinstance(major, str):
            raise ValueError("Invalid major: Major cannot be empty and must be a string.")
        if not email or "@" not in email:
            raise ValueError("Invalid email: Email must be a valid email address.")
        if not isinstance(gpa, (int, float)) or not (0.0 <= gpa <= 4.0):
            raise ValueError("Invalid GPA: GPA must be a number between 0.0 and 4.0.")

    @staticmethod
    def prepare_student_data(student_data):
        return {
            "name": student_data.get("name"),
            "age": student_data.get("age"),
            "major": student_data.get("major"),
            "email": student_data.get("email"),
            "gpa": student_data.get("gpa"),
        }