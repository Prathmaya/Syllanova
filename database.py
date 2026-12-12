import sqlite3
import os

BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH=os.path.join(BASE_DIR, "syllanova.db")

def create_database():
    connection=sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS subjects(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()

def add_subject(name):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "INSERT INTO subjects(name) VALUES(?)",
        (name,)
    )
    connection.commit()
    connection.close()

def get_subjects():
    connection=sqlite3.connect(DATABASE_PATH)

    subjects=connection.execute(
        "SELECT* FROM subjects"
    ).fetchall()

    connection.close()
    return subjects