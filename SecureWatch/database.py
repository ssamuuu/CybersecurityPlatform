import sqlite3
from datetime import datetime, timezone
import os
from pathlib import Path

DATABASE = os.getenv(
    "DATABASE_PATH",
    str(Path(__file__).resolve().parent.parent / "securewatch.db")
)

def get_connection():
    database_path = Path(DATABASE)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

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

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS threats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        analysis_id INTEGER NOT NULL,
        ip_address TEXT NOT NULL,
        failed_attempts INTEGER NOT NULL,
        is_brute_force INTEGER NOT NULL,
        created_at TEXT,
        FOREIGN KEY (analysis_id) REFERENCES analyses(id)
    )
""")    

    connection.commit()
    connection.close()

def save_analysis(failed, successful, total, failed_ips, brute_force_ips):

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

    analysis_id = cursor.lastrowid

    for ip, attempts in failed_ips.items():
        cursor.execute("""
            INSERT INTO threats (
                analysis_id,
                ip_address,
                failed_attempts,
                is_brute_force,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            analysis_id,
            ip,
            attempts,
            int(ip in brute_force_ips),
            created_at
        ))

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

def get_threats():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, analysis_id, ip_address,
               failed_attempts, is_brute_force, created_at
        FROM threats
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()

    threats = []

    for row in rows:
        threats.append({
            "id": row[0],
            "analysis_id": row[1],
            "ip_address": row[2],
            "failed_attempts": row[3],
            "is_brute_force": bool(row[4]),
            "created_at": row[5]
        })

    return threats