import sqlite3
from pathlib import Path

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE = BASE_DIR / "storage" / "users.db"

password_hasher = PasswordHasher()


def get_connection():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DATABASE)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def register_user(username, password):
    if not username or not password:
        return False

    password_hash = password_hasher.hash(password)

    try:
        with get_connection() as connection:
            connection.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
        return True

    except sqlite3.IntegrityError:
        return False


def authenticate_user(username, password):
    with get_connection() as connection:
        result = connection.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    if result is None:
        return False

    try:
        return password_hasher.verify(result[0], password)

    except (VerifyMismatchError, VerificationError):
        return False