import sqlite3
from .config import DB_NAME

def create_connection():
    """Create a database connection to the SQLite database."""
    connection = None
    try:
        connection = sqlite3.connect(DB_NAME)
        print("Connection to SQLite DB successful")
    except sqlite3.Error as e:
        print(f"The error '{e}' occurred")
    return connection

def create_students_table(connection):
    """Create the Students table in the database."""
    create_table_query = """
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        major TEXT,
        email TEXT UNIQUE NOT NULL,
        gpa REAL CHECK (gpa >= 0.0 AND gpa <= 4.0)
    );
    """
    try:
        cursor = connection.cursor()
        cursor.execute(create_table_query)
        connection.commit()
        print("Students table created successfully")
    except sqlite3.Error as e:
        print(f"The error '{e}' occurred")
