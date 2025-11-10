# CLI interface for the Student Management System

import sys
from .repository import StudentRepository
from .db import create_connection, create_students_table

class CLI:
    def __init__(self):
        self.connection = create_connection()
        create_students_table(self.connection)
        self.repository = StudentRepository(self.connection)

    def display_menu(self):
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

    def add_student(self):
        name = input("Enter student name: ") #comment
        age = int(input("Enter student age: "))
        major = input("Enter student major: ")
        email = input("Enter student email: ")
        gpa = float(input("Enter student GPA: "))
        self.repository.add_student(name, age, major, email, gpa)
        print("Student added successfully.")

    def view_students(self):
        students = self.repository.get_all_students()
        if not students:
            print("No students found.")
            return
        for student in students:
            print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Major: {student['major']}, Email: {student['email']}, GPA: {student['gpa']}")

    def update_student(self):
        student_id = int(input("Enter student ID to update: "))
        name = input("Enter new student name (leave blank to keep current): ")
        age = input("Enter new student age (leave blank to keep current): ")
        major = input("Enter new student major (leave blank to keep current): ")
        email = input("Enter new student email (leave blank to keep current): ")
        gpa = input("Enter new student GPA (leave blank to keep current): ")

        self.repository.update_student(student_id, name, age, major, email, gpa)
        print("Student updated successfully.")

    def delete_student(self):
        student_id = int(input("Enter student ID to delete: "))
        self.repository.delete_student(student_id)
        print("Student deleted successfully.")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Choose an option: ")
            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_students()
            elif choice == '3':
                self.update_student()
            elif choice == '4':
                self.delete_student()
            elif choice == '5':
                print("Exiting the system.")
                sys.exit()
            else:
                print("Invalid choice. Please try again.")
