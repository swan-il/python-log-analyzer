# Python Log Analyzer

A beginner-friendly Python project that analyzes simulated login records and detects suspicious login activity based on repeated failed attempts.

## Features

- Counts successful login attempts.
- Counts failed login attempts.
- Tracks failed login attempts for each IP address.
- Detects suspicious IP addresses.
- Generates a final security report.

## Technologies Used

- Python 3
- Lists and Tuples
- Dictionaries
- Loops and Conditional Statements

## Detection Rule

An IP address is flagged as suspicious if it has **3 or more failed login attempts**.

## Sample Output

```text
Successful Logins: 2
Failed Logins: 4
Total Login Attempts: 6

Failed Attempts Per IP:
{'192.168.1.20': 3, '192.168.1.10': 1}

Suspicious IP Addresses:
192.168.1.20 - Suspicious activity detected!

===== SECURITY REPORT =====
Total Login Attempts: 6
Successful Logins: 2
Failed Logins: 4
Suspicious IP Count: 1
Security Status: WARNING
```

## Learning Outcomes

Through this project, I practised:

- Python data structures.
- Dictionary-based counting.
- Iterating through login records.
- Basic security log analysis.
- Threshold-based suspicious activity detection.

## Note

This is an educational project using simulated login records. It is not a complete intrusion detection system.


Created as part of my Python and cybersecurity learning journey.
---

Created as part of my Python and cybersecurity learning journey.
