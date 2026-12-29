SECURESHARE

Final Security Assessment Report

Internship: CodSoft Cyber Security Internship
Project: Task 5, Secure File Sharing System
Technology: Python

1. Introduction

SecureShare is a Python-based application developed to demonstrate secure file handling and protection of confidential information.

The project incorporates encryption, password hashing, user authentication, file ownership verification, access control and activity logging.

2. Security Features Implemented

File Encryption and Decryption

Fernet symmetric encryption is used to encrypt confidential files and recover their original contents.

Password Protection

Argon2 password hashing is implemented to protect stored user passwords.

Access Control

SQLite is used to maintain file ownership records and verify whether users are authorized to access specific files.

Activity Logging

The application records important user activities and security events.

File Integrity Verification

SHA-256 hashing is used to compare original and decrypted documents.

3. Security Testing and Results

Test	Result
File encryption	Passed
File decryption	Passed
SHA-256 integrity verification	Passed
File ownership registration	Passed
Authorized access	Passed
Unauthorized access rejection	Passed
Authentication test	Requires final verification
Activity logging	Implemented, final verification pending

4. Identified Security Measures

* Symmetric encryption using Fernet.
* Argon2 password hashing.
* Parameterized SQL queries.
* File ownership verification.
* Unauthorized access rejection.
* Security event logging.
* SHA-256 integrity verification.

5. Limitations

The current implementation provides local encrypted file storage and access control. It does not yet support actual file transfers between separate computers over a network.

The encryption key is stored locally. Additional key management, secure network communication and production-level security controls would be required before deployment in a real organization.

6. Conclusion

SecureShare demonstrates practical cybersecurity principles through the protection of confidential files, password security, access control, encryption and integrity verification.

The project provides a foundation for understanding how secure file management applications can protect sensitive information.

Further improvements will focus on completing authentication verification, strengthening key management and implementing secure network-based file sharing.