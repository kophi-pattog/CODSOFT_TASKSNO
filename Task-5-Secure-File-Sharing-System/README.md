SecureShare: Secure File Sharing System

1. Project Overview

SecureShare is a Python-based secure file management prototype developed as part of the CodSoft Cyber Security Internship.

The application demonstrates how sensitive files can be protected using encryption, user authentication, file ownership verification, access control and activity logging.

2. Project Objectives

* Protect confidential files through encryption.
* Authenticate users before granting access.
* Prevent unauthorized users from accessing files belonging to other users.
* Allow authorized users to decrypt their files.
* Maintain records of important user activities and security events.
* Verify file integrity using SHA-256 hashing.

3. Technologies Used

* Python
* SQLite
* Cryptography (Fernet)
* Argon2
* SHA-256
* Visual Studio Code
* PowerShell

4. Main Features

File Encryption

Uses Fernet symmetric encryption to protect confidential documents.

File Decryption

Allows users to recover encrypted documents using the encryption key.

User Authentication

Uses Argon2 password hashing to protect stored user credentials.

Access Control

Maintains file ownership records and checks whether a user is authorized to access a particular file.

Activity Logging

Records important activities, including registration, login, encryption, decryption and security events.

File Integrity Verification

Uses SHA-256 hashes to compare original and decrypted files.

5. Project Structure

Task-5-Secure-File-Sharing-System/
│
├── src/
│   ├── encryption.py
│   ├── authentication.py
│   ├── access_control.py
│   └── activity_logger.py
│
├── storage/
│   └── confidential_document.txt
│
├── encrypted_files/
│
├── reports/
│
├── screenshots/
│
├── logs/
│
├── tests/
│   ├── test_encryption.py
│   ├── test_authentication.py
│   ├── test_access_control.py
│   └── test_activity_logger.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md

6. Installation

Install the required dependencies:

python -m pip install -r requirements.txt

7. Running the Application

Navigate to the project directory and execute:

python main.py

Register a user or log in to access the SecureShare application menu.

8. Security Measures

* Fernet encryption for file confidentiality.
* Argon2 password hashing.
* Parameterized SQL queries to reduce SQL injection risks.
* User-based file ownership verification.
* Unauthorized access rejection.
* Activity and security event logging.
* SHA-256 file integrity verification.

9. Testing

The project includes individual tests for:

1. File encryption and decryption.
2. User registration and authentication.
3. File ownership and access control.
4. Activity and security event logging.

Tests can be executed individually using:

python .\tests\test_encryption.py
python .\tests\test_authentication.py
python .\tests\test_access_control.py
python .\tests\test_activity_logger.py

Final test results should be documented after all outstanding issues are resolved.

10. Project Limitations

This implementation currently demonstrates local encrypted file storage and user-based access control. It does not yet implement actual file transfer between separate computers over a network.

The encryption key is maintained locally, so this implementation is an educational prototype rather than a production-ready multi-user file-sharing service.

11. Conclusion

SecureShare demonstrates important cybersecurity principles, including confidentiality, authentication, access control, encryption, integrity verification and security monitoring.

The project provides a practical demonstration of how sensitive digital information can be protected against unauthorized access.