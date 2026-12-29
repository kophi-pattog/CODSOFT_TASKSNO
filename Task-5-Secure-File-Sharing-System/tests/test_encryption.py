import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.encryption import encrypt_file, decrypt_file

storage = BASE_DIR / "storage"
storage.mkdir(exist_ok=True)

original_file = storage / "test_document.txt"
decrypted_file = storage / "decrypted_document.txt"

original_content = "SecureShare encryption and decryption test."

original_file.write_text(original_content, encoding="utf-8")

print("Starting SecureShare encryption test...")

encrypted_file = encrypt_file(original_file)

print("File encryption successful.")
print(f"Encrypted file: {encrypted_file}")

decrypt_file(encrypted_file, decrypted_file)

print("File decryption successful.")

decrypted_content = decrypted_file.read_text(encoding="utf-8")

assert decrypted_content == original_content

print("File integrity verification successful.")
print("\nTEST PASSED")