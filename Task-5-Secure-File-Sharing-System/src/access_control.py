import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE = BASE_DIR / "storage" / "users.db"


def get_connection():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DATABASE)


def initialize_access_control():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS file_permissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                owner TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(filename, owner)
            )
        """)


def register_file_owner(filename, username):
    if not filename or not username:
        return False

    safe_filename = Path(filename).name

    if safe_filename != filename:
        return False

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO file_permissions (filename, owner)
                VALUES (?, ?)
                """,
                (safe_filename, username)
            )
        return True

    except sqlite3.IntegrityError:
        return False


def can_access_file(filename, username):
    if not filename or not username:
        return False

    safe_filename = Path(filename).name

    if safe_filename != filename:
        return False

    with get_connection() as connection:
        result = connection.execute(
            """
            SELECT 1 FROM file_permissions
            WHERE filename = ? AND owner = ?
            """,
            (safe_filename, username)
        ).fetchone()

    return result is not None


def get_user_files(username):
    with get_connection() as connection:
        results = connection.execute(
            """
            SELECT filename FROM file_permissions
            WHERE owner = ?
            ORDER BY created_at DESC
            """,
            (username,)
        ).fetchall()

    return [row[0] for row in results]