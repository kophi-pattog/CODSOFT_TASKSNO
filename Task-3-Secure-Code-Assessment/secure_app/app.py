import sqlite3
from pathlib import Path
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
DATABASE = Path(__file__).with_name("users.db")
password_hasher = PasswordHasher()
def get_connection():
    return sqlite3.connect(DATABASE)
def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()
def register_user(username, password):
    if not username or not password:
        return False
    password_hash = password_hasher.hash(password)
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()
def authenticate(username, password):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    connection.close()
    if result is None:
        return False
    try:
        password_hasher.verify(result[0], password)
        return True
    except (VerifyMismatchError, VerificationError):
        return False
def main():
    initialize_database()
    print("Secure Code Assessment Application")
    print("1. Register")
    print("2. Login")
    choice = input("Select an option: ")
    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")
        if register_user(username, password):
            print("Registration successful.")
        else:
            print("Registration failed. Username may already exist.")
    elif choice == "2":
        username = input("Enter username: ")
        password = input("Enter password: ")
        if authenticate(username, password):
            print("Authentication successful.")
        else:
            print("Invalid username or password.")
    else:
        print("Invalid selection.")
if __name__ == "__main__":
    main()