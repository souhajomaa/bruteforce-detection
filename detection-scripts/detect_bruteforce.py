from collections import Counter

log_file = "auth.log"
failed_ips = []

with open(log_file, "r") as f:
    for line in f:
        if "Failed password" in line:
            parts = line.split()
            ip = parts[-4]
            failed_ips.append(ip)

count = Counter(failed_ips)

print("\n=== SSH BRUTE FORCE DETECTION REPORT ===\n")

for ip, attempts in count.items():
    print(f"IP: {ip} | Failed attempts: {attempts}")

    if attempts >= 3:
        print("⚠️ ALERT: Possible brute force detected!\n")
    else:
        print("Status: Normal\n")

