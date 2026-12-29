from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken


BASE_DIR = Path(__file__).resolve().parent.parent
KEY_FILE = BASE_DIR / "storage" / "secret.key"
ENCRYPTED_DIR = BASE_DIR / "encrypted_files"


def generate_key():
    KEY_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not KEY_FILE.exists():
        key = Fernet.generate_key()
        KEY_FILE.write_bytes(key)

    return KEY_FILE.read_bytes()


def encrypt_file(file_path):
    source = Path(file_path)

    if not source.is_file():
        raise FileNotFoundError("The selected file does not exist.")

    key = generate_key()
    cipher = Fernet(key)

    file_data = source.read_bytes()
    encrypted_data = cipher.encrypt(file_data)

    ENCRYPTED_DIR.mkdir(parents=True, exist_ok=True)

    encrypted_path = ENCRYPTED_DIR / f"{source.name}.encrypted"
    encrypted_path.write_bytes(encrypted_data)

    return encrypted_path


def decrypt_file(encrypted_path, output_path):
    encrypted_file = Path(encrypted_path)
    destination = Path(output_path)

    if not encrypted_file.is_file():
        raise FileNotFoundError("The encrypted file does not exist.")

    key = generate_key()
    cipher = Fernet(key)

    encrypted_data = encrypted_file.read_bytes()

    try:
        decrypted_data = cipher.decrypt(encrypted_data)
    except InvalidToken:
        raise ValueError("Decryption failed. The encryption key is invalid or the file has been modified.")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(decrypted_data)

    return destination