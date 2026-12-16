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
    subject_columns=connection.execute(
        "PRAGMA table_info(subjects)"
    ).fetchall()
    subject_column_names=[column[1]for column in subject_columns]

    if "exam_date" not in subject_column_names:
        connection.execute(
            "ALTER TABLE subjects ADD COLUMN exam_date TEXT"
        )

    chapter_columns=connection.execute(
        "PRAGMA table_info(chapters)"
    ).fetchall()

    chapter_columns_names=[column[1] for column in chapter_columns]

    if "confidence" not in chapter_columns_names:
        connection.execute(
            "ALTER TABLE chapters ADD COLUMN confidence INTEGER NOT NULL DEFAULT 3"
        )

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
        "SELECT id, name,exam_date FROM subjects"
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

def update_confidence(chapter_id,confidence):
    connection=sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "UPDATE chapters SET confidence=? WHERE id=?",
        (confidence,chapter_id)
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
        SELECT chapters.id, chapters.name, chapters.subject_id, subjects.name, chapters.status,chapters.confidence
        FROM chapters
        JOIN subjects ON chapters.subject_id=subjects.id
    """).fetchall()
    connection.close()
    return chapters

def get_progress():
    connection=sqlite3.connect(DATABASE_PATH)
    progress=connection.execute("""
        SELECT
            subjects.id,
            subjects.name,
            COUNT(chapters.id),
            SUM(CASE WHEN chapters.status='Completed' THEN 1 ELSE 0 END)
        FROM subjects
        LEFT JOIN chapters ON subjects.id=chapters.subject_id
        GROUP BY subjects.id
    """).fetchall()
    connection.close()
    return progress

def get_overall_progress():
    connection=sqlite3.connect(DATABASE_PATH)
    result=connection.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN status='Completed' THEN 1 ELSE 0 END)
        FROM chapters
    """).fetchone()
    connection.close()
    total=result[0]
    completed=result[1]or 0
    percentage=round(completed/total*100) if total>0 else 0
    return{
        "total":total,
        "completed":completed,
        "percentage":percentage
    }

def update_exam_date(subject_id, exam_date):
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "UPDATE subjects SET exam_date=? WHERE id=?",
        (exam_date, subject_id)
    )
    connection.commit()
    connection.close()

def get_exam_dates():
    connection=sqlite3.connect(DATABASE_PATH)
    exam_dates=connection.execute(
        "SELECT id,name,exam_date FROM subjects WHERE exam_date IS NOT NULL AND exam_date!='' ORDER BY exam_date ASC"""
    ).fetchall()
    connection.close()
    return exam_dates

def get_needs_attention():
    connection=sqlite3.connect(DATABASE_PATH)
    chapters=connection.execute("""
        SELECT
            chapters.id,
            chapters.name,
            subjects.name,
            chapters.status,
            chapters.confidence
        FROM chapters
        JOIN subjects ON chapters.subject_id=subjects.id
        WHERE chapters.confidence<=2
        ORDER BY
            CASE
                WHEN chapters.confidence=1 THEN 1
                WHEN chapters.status='Not Started' THEN 2
                ELSE 3
            END
    """).fetchall()
    connection.close()
    return chapters