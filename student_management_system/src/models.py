class Student:
    def __init__(self, student_id, name, age, major, email, gpa):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.major = major
        self.email = email
        self.gpa = gpa

    def __repr__(self):
        return f"Student(ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Major: {self.major}, Email: {self.email}, GPA: {self.gpa})"