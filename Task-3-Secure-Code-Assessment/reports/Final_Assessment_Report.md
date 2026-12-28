Final Security Assessment Report

CodSoft Cyber Security Internship: Task 3

1. Introduction

This assessment examined an intentionally vulnerable Python application, identified security weaknesses and implemented a more secure version.

2. Tools Used

* Python
* Bandit
* SQLite
* Argon2
* Visual Studio Code

3. Vulnerabilities Identified

The original application contained:

* Hardcoded credentials.
* Weak MD5 password hashing.
* Potential SQL injection.
* Unsafe use of the eval() function.

4. Remediation

The secure application introduced:

* Removal of hardcoded credentials.
* Argon2 password hashing.
* Parameterized SQL queries.
* Removal of eval().
* User registration and authentication functionality.
* Handling of invalid credentials and duplicate usernames.

5. Security Scan Results

Bandit was used to scan both application versions.

The reported secure scan indicated:

* No issues identified.
* Zero high-severity issues.
* Zero medium-severity issues.
* Zero low-severity issues.
* Zero skipped files.

6. Functional Testing

Test	Expected result	Outcome
User registration	Registration successful	Passed
Login with correct password	Authentication successful	Passed
Login with incorrect password	Invalid username or password	Passed

7. Conclusion

The assessment demonstrated how common insecure coding practices can introduce application vulnerabilities.

The secure implementation applied improved password storage, parameterized database queries and safer application logic.

The project demonstrates practical application security assessment and secure coding principles.