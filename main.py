logs = [
    ("192.168.1.10", "SUCCESS"),
    ("192.168.1.20", "FAILED"),
    ("192.168.1.20", "FAILED"),
    ("192.168.1.30", "SUCCESS"),
    ("192.168.1.20", "FAILED"),
    ("192.168.1.10", "FAILED")
]

success_count = 0
failed_count = 0
failed_attempts = {}

for ip, status in logs:

    if status == "SUCCESS":
        success_count += 1

    elif status == "FAILED":
        failed_count += 1
      
        if ip in failed_attempts:
          failed_attempts[ip] += 1
        else:
          failed_attempts[ip] = 1

print("Successful Logins:", success_count)
print("Failed Logins:", failed_count)
print("Total Login Attempts:", success_count + failed_count)
print("Failed Attempts Per IP:", failed_attempts)

print("\nSuspicious IP Addresses:")

for ip, count in failed_attempts.items():
    if count >= 3:
        print(ip, "- Suspicious activity detected!")


suspicious_count = 0

for ip, count in failed_attempts.items():
    if count >= 3:
        suspicious_count += 1

print("\n===== SECURITY REPORT =====")
print("Total Login Attempts:", success_count + failed_count)
print("Successful Logins:", success_count)
print("Failed Logins:", failed_count)
print("Suspicious IP Count:", suspicious_count)

if suspicious_count > 0:
    print("Security Status: WARNING")
else:
    print("Security Status: NORMAL")
