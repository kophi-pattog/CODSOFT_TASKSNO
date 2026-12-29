from pathlib import Path

from src.authentication import (
    initialize_database,
    register_user,
    authenticate_user
)

from src.encryption import encrypt_file, decrypt_file

from src.access_control import (
    initialize_access_control,
    register_file_owner,
    can_access_file,
    get_user_files
)

from src.activity_logger import (
    log_activity,
    log_security_event
)


BASE_DIR = Path(__file__).resolve().parent
ENCRYPTED_DIR = BASE_DIR / "encrypted_files"
DECRYPTED_DIR = BASE_DIR / "storage" / "decrypted_files"


def register():
    print("\nUSER REGISTRATION")

    username = input("Create username: ").strip()
    password = input("Create password: ")

    if register_user(username, password):
        print("Registration successful.")
        log_activity(username, "REGISTRATION", "New account created.")
    else:
        print("Registration failed. Username may already exist.")


def login():
    print("\nUSER LOGIN")

    username = input("Username: ").strip()
    password = input("Password: ")

    if authenticate_user(username, password):
        print("\nAuthentication successful.")
        log_activity(username, "LOGIN", "User logged in successfully.")
        return username

    print("Invalid username or password.")
    log_security_event(username, "FAILED_LOGIN", "Authentication failed.")
    return None


def encrypt_user_file(username):
    file_path = input("Enter the full path of the file: ").strip().strip('"')

    try:
        encrypted_path = encrypt_file(file_path)

        if register_file_owner(encrypted_path.name, username):
            print(f"\nFile encrypted successfully: {encrypted_path.name}")
            log_activity(
                username,
                "FILE_ENCRYPTION",
                encrypted_path.name
            )
        else:
            print("File encrypted, but ownership registration failed.")

    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"Encryption failed: {error}")


def decrypt_user_file(username):
    user_files = get_user_files(username)

    if not user_files:
        print("You have no registered encrypted files.")
        return

    print("\nYOUR ENCRYPTED FILES")

    for number, filename in enumerate(user_files, start=1):
        print(f"{number}. {filename}")

    selected = input("\nEnter the encrypted filename: ").strip()

    if Path(selected).name != selected or not selected.endswith(".encrypted"):
        print("Invalid filename.")
        return

    if not can_access_file(selected, username):
        print("Access denied.")
        log_security_event(
            username,
            "UNAUTHORIZED_FILE_ACCESS",
            selected
        )
        return

    encrypted_path = ENCRYPTED_DIR / selected

    if not encrypted_path.is_file():
        print("Encrypted file not found.")
        return

    original_name = selected[:-len(".encrypted")]
    output_path = DECRYPTED_DIR / original_name

    try:
        decrypted_path = decrypt_file(encrypted_path, output_path)

        print(f"\nFile decrypted successfully: {decrypted_path}")

        log_activity(
            username,
            "FILE_DECRYPTION",
            selected
        )

    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"Decryption failed: {error}")
        log_security_event(
            username,
            "DECRYPTION_FAILURE",
            selected
        )


def show_user_files(username):
    files = get_user_files(username)

    print("\nYOUR REGISTERED FILES")

    if not files:
        print("No files found.")
        return

    for filename in files:
        print(filename)


def user_menu(username):
    while True:
        print("\n" + "=" * 40)
        print("SECURESHARE MAIN MENU")
        print("=" * 40)
        print("1. Encrypt a file")
        print("2. Decrypt a file")
        print("3. View my files")
        print("4. Logout")

        choice = input("Select an option: ").strip()

        if choice == "1":
            encrypt_user_file(username)

        elif choice == "2":
            decrypt_user_file(username)

        elif choice == "3":
            show_user_files(username)

        elif choice == "4":
            log_activity(username, "LOGOUT", "User logged out.")
            print("You have logged out successfully.")
            break

        else:
            print("Invalid selection. Try again.")


def main():
    initialize_database()
    initialize_access_control()

    print("=" * 40)
    print("WELCOME TO SECURESHARE")
    print("SECURE FILE SHARING SYSTEM")
    print("=" * 40)

    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            register()

        elif choice == "2":
            username = login()

            if username:
                user_menu(username)

        elif choice == "3":
            print("Thank you for using SecureShare.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()