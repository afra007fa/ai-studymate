import sqlite3
from pathlib import Path
from datetime import datetime


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "studymate_progress.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total_questions INTEGER NOT NULL,
            percentage REAL NOT NULL,
            attempted_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weak_topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            topic TEXT NOT NULL,
            incorrect_count INTEGER DEFAULT 0,
            updated_at TEXT NOT NULL,
            UNIQUE(document_name, topic)
        )
    """)

    connection.commit()
    connection.close()


# ============================================================
# SAVE QUIZ RESULT
# ============================================================

def save_quiz_result(
    document_name,
    score,
    total_questions,
    incorrect_topics
):
    percentage = (
        score / total_questions * 100
        if total_questions > 0
        else 0
    )

    attempted_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO quiz_attempts (
            document_name,
            score,
            total_questions,
            percentage,
            attempted_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        document_name,
        score,
        total_questions,
        percentage,
        attempted_at
    ))

    for topic in incorrect_topics:
        cursor.execute("""
            INSERT INTO weak_topics (
                document_name,
                topic,
                incorrect_count,
                updated_at
            )
            VALUES (?, ?, 1, ?)

            ON CONFLICT(document_name, topic)
            DO UPDATE SET
                incorrect_count = incorrect_count + 1,
                updated_at = excluded.updated_at
        """, (
            document_name,
            topic,
            attempted_at
        ))

    connection.commit()
    connection.close()


# ============================================================
# GET PROGRESS SUMMARY
# ============================================================

def get_progress_summary(document_name):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(AVG(percentage), 0)
        FROM quiz_attempts
        WHERE document_name = ?
    """, (document_name,))

    result = cursor.fetchone()

    total_quizzes = result[0]
    average_score = result[1]

    cursor.execute("""
        SELECT topic
        FROM weak_topics
        WHERE document_name = ?
        ORDER BY incorrect_count DESC
    """, (document_name,))

    weak_topics = [
        row[0]
        for row in cursor.fetchall()
    ]

    connection.close()

    return {
        "total_quizzes": total_quizzes,
        "average_score": average_score,
        "weak_topics": weak_topics
    }


# ============================================================
# GET QUIZ HISTORY
# ============================================================

def get_quiz_history(document_name):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            score,
            total_questions,
            percentage,
            attempted_at
        FROM quiz_attempts
        WHERE document_name = ?
        ORDER BY id ASC
    """, (document_name,))

    rows = cursor.fetchall()
    connection.close()

    history = []

    for row in rows:
        history.append({
            "score": row[0],
            "total_questions": row[1],
            "percentage": row[2],
            "attempted_at": row[3]
        })

    return history