import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.access_control import (
    initialize_access_control,
    register_file_owner,
    can_access_file,
    get_user_files,
    get_connection
)

initialize_access_control()

filename = "confidential_test_document.txt"
owner = "alice_test"
unauthorized_user = "bob_test"

with get_connection() as connection:
    connection.execute(
        "DELETE FROM file_permissions WHERE filename = ?",
        (filename,)
    )

print("Starting access control tests...")

assert register_file_owner(filename, owner) is True
print("File ownership registration: PASSED")

assert can_access_file(filename, owner) is True
print("Authorized file access: PASSED")

assert can_access_file(filename, unauthorized_user) is False
print("Unauthorized access rejection: PASSED")

assert filename in get_user_files(owner)
print("User file listing: PASSED")

assert filename not in get_user_files(unauthorized_user)
print("File ownership isolation: PASSED")

print("\nALL ACCESS CONTROL TESTS PASSED")