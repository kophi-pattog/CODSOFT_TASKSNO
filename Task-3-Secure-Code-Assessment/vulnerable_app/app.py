import hashlib
import sqlite3

DATABASE = "users.db"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin12345"

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def authenticate(username, password):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

    cursor.execute(query)

    result = cursor.fetchone()
    connection.close()

    return result


def calculate(expression):
    return eval(expression)


def main():
    print("Secure Code Assessment Lab")
    print("Sample application created for security assessment.")
    print("This application contains intentionally vulnerable code.")


if __name__ == "__main__":
    main()