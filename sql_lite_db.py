import sqlite3
import json


def create_table():
    conn = sqlite3.connect("finance.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_report(report):
    conn = sqlite3.connect("finance.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reports (report) VALUES (?)",
        (json.dumps(report),)
    )
    
def get_reports():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM reports ORDER BY id DESC"
    )

    reports = cursor.fetchall()
    conn.close()

    return reports
    conn.commit()
    conn.close()