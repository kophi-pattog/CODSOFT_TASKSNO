VULNERABILITY ASSESSMENT REPORT

Project: Secure Code Assessment

Internship: CodSoft Cyber Security Internship
Assessment Type: Static Application Security Testing (SAST) and Manual Code Review

1. Introduction

This assessment examines a deliberately vulnerable Python application to identify security weaknesses, understand their potential impact, and recommend appropriate remediation measures.

Bandit was used as the primary static analysis tool, supported by manual source-code inspection.

2. Tools Used

* Python
* Bandit
* Visual Studio Code
* Manual Source Code Review

3. Identified Vulnerabilities

Finding 1: Hardcoded Credentials

Bandit Test ID: B105

Description: Administrator credentials are directly stored in the application’s source code.

Affected Code:

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin12345"

Impact: Unauthorized individuals who access the source code may obtain the administrator credentials.

Recommendation: Remove hardcoded credentials and use secure configuration management. Apply appropriate password storage and authentication controls.

Finding 2: Weak Password Hashing

Bandit Test ID: B324

Description: The application uses MD5 to hash passwords.

Affected Code:

hashlib.md5(password.encode()).hexdigest()

Impact: MD5 is computationally fast and unsuitable for password storage, making password cracking easier if hashes are exposed.

Recommendation: Use a dedicated password-hashing algorithm such as Argon2id, bcrypt or scrypt, with appropriate parameters.

Finding 3: Potential SQL Injection

Bandit Test ID: B608

Description: The application constructs SQL statements using string formatting and inserts user-controlled values directly into the query.

Affected Code:

query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

Impact: An attacker may manipulate database queries through specially crafted input, potentially bypassing authentication or accessing unauthorized information.

Recommendation: Use parameterized SQL queries and avoid directly combining user input with SQL statements.

Finding 4: Unsafe Use of eval()

Bandit Test ID: B307

Description: The application uses Python’s eval() function to evaluate an expression supplied to the function.

Affected Code:

return eval(expression)

Impact: Untrusted input could cause arbitrary Python code execution.

Recommendation: Remove eval() and implement a restricted, purpose-built expression parser if calculation functionality is required.

4. Assessment Summary

Finding	Bandit ID	Recommended Action
Hardcoded credentials	B105	Secure configuration management
Weak MD5 hashing	B324	Use Argon2id, bcrypt or scrypt
Potential SQL injection	B608	Parameterized SQL queries
Unsafe eval()	B307	Remove unsafe evaluation

5. Assessment Methodology

The assessment involved:

1. Reviewing the Python application’s source code.
2. Running Bandit static analysis.
3. Examining the reported security findings.
4. Manually reviewing the SQL query construction.
5. Identifying potential security impacts.
6. Recommending secure coding alternatives.

6. Conclusion

The assessment identified four security weaknesses involving credential management, password hashing, SQL query construction and unsafe expression evaluation.

The findings demonstrate the importance of secure coding practices and regular source-code security assessments.

The next stage of this project will implement appropriate security improvements and perform another static analysis scan to evaluate the remediation.

Assessment Status: Initial vulnerability identification completed.