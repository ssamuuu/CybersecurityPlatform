import sqlite3
from datetime import datetime, timezone

DATABASE = "securewatch.db"

def get_connection():
    connection = sqlite3.connect(DATABASE)
    return connection

def create_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            failed_logins INTEGER NOT NULL,
            successful_logins INTEGER NOT NULL,
            total_logins INTEGER NOT NULL,
            created_at TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(analyses)")
    columns = [column[1] for column in cursor.fetchall()]

    if "created_at" not in columns:
        cursor.execute("""
            ALTER TABLE analyses
            ADD COLUMN created_at TEXT
        """)

    connection.commit()
    connection.close()

def save_analysis(failed, successful, total):

    created_at = datetime.now(timezone.utc).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analyses (
            failed_logins,
            successful_logins,
            total_logins,
            created_at 
        )
        VALUES (?, ?, ?, ?)
    """, (failed, successful, total, created_at))

    connection.commit()
    connection.close()

def get_analyses():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, failed_logins, successful_logins, total_logins, created_at
        FROM analyses
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()

    analyses = []

    for row in rows:
        analyses.append({
            "id": row[0],
            "failed_logins": row[1],
            "successful_logins": row[2],
            "total_logins": row[3],
            "created_at": row[4]
        })

    return analyses

if __name__ == "__main__":
    create_table()
    print("Database and table created successfully!")

    analyses = get_analyses()

    print("\nSecureWatch - Analysis History")
    for analysis in analyses:
        print(analysis)