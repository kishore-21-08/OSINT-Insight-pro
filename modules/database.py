import sqlite3
import os

os.makedirs("database", exist_ok=True)

DATABASE = "database/osint.db"


def create_database():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            search_type TEXT,

            query TEXT,

            result TEXT,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()
    conn.close()


def save_history(search_type, query, result):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history
        (search_type, query, result)
        VALUES (?, ?, ?)
    """, (search_type, query, result))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_statistics():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM history")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM history WHERE search_type='domain'")
    domain = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM history WHERE search_type='email'")
    email = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM history WHERE search_type='username'")
    username = cursor.fetchone()[0]

    conn.close()

    return {
        "total": total,
        "domain": domain,
        "email": email,
        "username": username
    }


def delete_history(search_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM history WHERE id=?",
        (search_id,)
    )

    conn.commit()
    conn.close()


def clear_history():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()


# Initialize database
create_database()