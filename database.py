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

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chapters(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            subject_id INTEGER NOT NULL,
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    """)

    columns=connection.execute(
        "PRAGMA table_info(chapters)"
    ).fetchall()
    column_names=[column[1] for column in columns]
    if "status" not in column_names:
        connection.execute(
            "ALTER TABLE chapters ADD COLUMN status TEXT NOT NULL DEFAULT 'Not Started'"
        )
    if "name" not in column_names:
        connection.execute(
            "ALTER TABLE chapters ADD COLUMN name TEXT NOT NULL DEFAULT ''"
        )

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

def add_chapter(name,subject_id):
    connection=sqlite3.connect(DATABASE_PATH)

    connection.execute(
        "INSERT INTO chapters(name,subject_id) VALUES(?,?)",
        (name,subject_id)
    )
    connection.commit()
    connection.close()

def update_status(chapter_id, status):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "UPDATE chapters SET status=? WHERE id=?",
        (status,chapter_id)
    )
    connection.commit()
    connection.close()

def edit_chapter(chapter_id,new_name):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "UPDATE chapters SET name=? WHERE id=?",
        (new_name,chapter_id)
    )
    connection.commit()
    connection.close()

def delete_chapter(chapter_id):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "DELETE FROM chapters WHERE id=?",
        (chapter_id,)
    )
    connection.commit()
    connection.close()

def edit_subject(subject_id,new_name):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "UPDATE subjects SET name=? WHERE id=?",
        (new_name,subject_id) 
    )
    connection.commit()
    connection.close()

def delete_subject(subject_id):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "DELETE FROM chapters WHERE subject_id=?",
        (subject_id,)
    )
    connection.execute(
        "DELETE FROM subjects WHERE id=?",
        (subject_id,)
    )
    connection.commit()
    connection.close()

def get_chapters():
    connection=sqlite3.connect(DATABASE_PATH)
    chapters=connection.execute("""
        SELECT chapters.id, chapters.name, chapters.subject_id, subjects.name, chapters.status
        FROM chapters
        JOIN subjects ON chapters.subject_id=subjects.id
    """).fetchall()
    connection.close()
    return chapters
