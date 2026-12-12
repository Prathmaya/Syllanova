import sqlite3

def create_database():
    connection=sqlite3.connect("syllanova.db")
    connection.execute("""
    CREATE TABLE IF NOT EXISTS syllabus(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
        )
    """)
    connection.close()