import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.activity_logger import (
    log_activity,
    log_security_event,
    LOG_FILE
)

print("Starting SecureShare activity logging test...")

log_activity(
    "alice_test",
    "LOGIN",
    "User logged in successfully."
)

log_activity(
    "alice_test",
    "FILE_ENCRYPTION",
    "confidential_document.txt encrypted."
)

log_security_event(
    "bob_test",
    "UNAUTHORIZED_ACCESS",
    "Attempted to access another user's file."
)

assert LOG_FILE.exists()

log_contents = LOG_FILE.read_text(encoding="utf-8")

assert "LOGIN" in log_contents
assert "FILE_ENCRYPTION" in log_contents
assert "UNAUTHORIZED_ACCESS" in log_contents

print("Successful activity logging: PASSED")
print("Security event logging: PASSED")
print("Log file creation: PASSED")

print("\nALL ACTIVITY LOGGING TESTS PASSED")