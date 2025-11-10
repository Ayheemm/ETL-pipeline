import sqlite3

class StudentRepository:
    def __init__(self, db_connection):
        self.connection = db_connection

    def add_student(self, name, age, major, email, gpa):
        try:
            cursor = self.connection.cursor()
            query = "INSERT INTO Students (name, age, major, email, gpa) VALUES (?, ?, ?, ?, ?)"
            cursor.execute(query, (name, age, major, email, gpa))
            self.connection.commit()
        except sqlite3.Error as e:
            print(f"Error adding student: {e}")
        finally:
            cursor.close()

    def get_all_students(self):
        try:
            self.connection.row_factory = sqlite3.Row
            cursor = self.connection.cursor()
            cursor.execute("SELECT * FROM Students")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except sqlite3.Error as e:
            print(f"Error retrieving students: {e}")
            return []
        finally:
            cursor.close()

    def update_student(self, student_id, name, age, major, email, gpa):
        try:
            cursor = self.connection.cursor()
            updates = []
            params = []
            
            if name:
                updates.append("name=?")
                params.append(name)
            if age:
                updates.append("age=?")
                params.append(int(age))
            if major:
                updates.append("major=?")
                params.append(major)
            if email:
                updates.append("email=?")
                params.append(email)
            if gpa:
                updates.append("gpa=?")
                params.append(float(gpa))
            
            if updates:
                params.append(student_id)
                query = f"UPDATE Students SET {', '.join(updates)} WHERE id=?"
                cursor.execute(query, tuple(params))
                self.connection.commit()
        except sqlite3.Error as e:
            print(f"Error updating student: {e}")
        finally:
            cursor.close()

    def delete_student(self, student_id):
        try:
            cursor = self.connection.cursor()
            query = "DELETE FROM Students WHERE id=?"
            cursor.execute(query, (student_id,))
            self.connection.commit()
            print("Student deleted successfully.")
        except sqlite3.Error as e:
            print(f"Error deleting student: {e}")
        finally:
            cursor.close()
