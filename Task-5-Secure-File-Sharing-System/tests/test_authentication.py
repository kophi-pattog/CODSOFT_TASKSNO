import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.authentication import (
    initialize_database,
    register_user,
    authenticate_user
)

initialize_database()

username = "secure_user_test"
password = "SecureShare@2026"

print("Starting authentication tests...")

assert register_user(username, password) is True
print("User registration: PASSED")

assert authenticate_user(username, password) is True
print("Correct password authentication: PASSED")

assert authenticate_user(username, "WrongPassword123") is False
print("Incorrect password rejection: PASSED")

assert register_user(username, password) is False
print("Duplicate username prevention: PASSED")

print("\nALL AUTHENTICATION TESTS PASSED")