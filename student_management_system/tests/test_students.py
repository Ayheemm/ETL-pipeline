import unittest
from src.db import connect_to_database, create_students_table
from src.models import Student
from src.repository import add_student, get_all_students, update_student, delete_student

class TestStudentManagementSystem(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.connection = connect_to_database()
        create_students_table(cls.connection)

    def test_add_student(self):
        student = Student(id=1, name="John Doe", age=20, major="Computer Science", email="john@example.com", gpa=3.5)
        result = add_student(self.connection, student)
        self.assertTrue(result)

    def test_get_all_students(self):
        students = get_all_students(self.connection)
        self.assertIsInstance(students, list)

    def test_update_student(self):
        student = Student(id=1, name="John Doe", age=21, major="Computer Science", email="john@example.com", gpa=3.6)
        result = update_student(self.connection, student)
        self.assertTrue(result)

    def test_delete_student(self):
        result = delete_student(self.connection, 1)
        self.assertTrue(result)

    @classmethod
    def tearDownClass(cls):
        cls.connection.close()

if __name__ == '__main__':
    unittest.main()