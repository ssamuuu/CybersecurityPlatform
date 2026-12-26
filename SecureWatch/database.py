import sqlite3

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
            total_logins INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def save_analysis(failed, successful, total):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analyses (
            failed_logins,
            successful_logins,
            total_logins
        )
        VALUES (?, ?, ?)
    """, (failed, successful, total))

    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_table()
    print("Database and table created successfully!")
