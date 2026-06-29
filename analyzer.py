import re
from collections import Counter
import os

SYSLOG = "logs/syslog.log"
AUTHLOG = "logs/auth.log"
REPORT = "reports/report.txt"

failed_logins = 0
accepted_logins = 0

errors = []
warnings = []
criticals = []
fatals = []
service_failures = []

print("=" * 50)
print("Linux Log Analyzer Started")
print("=" * 50)

# -------------------------
# AUTH LOG ANALYSIS
# -------------------------

if os.path.exists(AUTHLOG):

    with open(AUTHLOG, "r") as file:

        for line in file:

            if "Failed password" in line:
                failed_logins += 1

            if "Accepted password" in line:
                accepted_logins += 1

# -------------------------
# SYSLOG ANALYSIS
# -------------------------

if os.path.exists(SYSLOG):

    with open(SYSLOG, "r") as file:

        for line in file:

            if "ERROR" in line:
                errors.append(line.strip())

            if "WARNING" in line:
                warnings.append(line.strip())

            if "CRITICAL" in line:
                criticals.append(line.strip())

            if "FATAL" in line:
                fatals.append(line.strip())

            if "Service Failed" in line:
                service_failures.append(line.strip())

# -------------------------
# FIND MOST COMMON ERROR
# -------------------------

error_messages = []

for e in errors:
    message = e.split("ERROR")[-1].strip()
    error_messages.append(message)

if error_messages:
    common_error = Counter(error_messages).most_common(1)[0]
else:
    common_error = ("None", 0)

# -------------------------
# PRINT SUMMARY
# -------------------------

print("\nSummary\n")

print("Failed Logins :", failed_logins)
print("Successful Logins :", accepted_logins)
print("Errors :", len(errors))
print("Warnings :", len(warnings))
print("Critical Issues :", len(criticals))
print("Fatal Issues :", len(fatals))
print("Service Failures :", len(service_failures))

print("\nMost Frequent Error:")
print(common_error[0])

# -------------------------
# SAVE REPORT
# -------------------------

os.makedirs("reports", exist_ok=True)

with open(REPORT, "w") as report:

    report.write("="*50+"\n")
    report.write("Linux Log Analysis Report\n")
    report.write("="*50+"\n\n")

    report.write(f"Failed Logins : {failed_logins}\n")
    report.write(f"Successful Logins : {accepted_logins}\n")
    report.write(f"Errors : {len(errors)}\n")
    report.write(f"Warnings : {len(warnings)}\n")
    report.write(f"Critical Issues : {len(criticals)}\n")
    report.write(f"Fatal Issues : {len(fatals)}\n")
    report.write(f"Service Failures : {len(service_failures)}\n\n")

    report.write("Most Frequent Error\n")
    report.write(common_error[0]+"\n\n")

    report.write("Detailed Errors\n")
    report.write("-"*50+"\n")

    for error in errors:
        report.write(error+"\n")

print("\nReport Generated Successfully!")
print("Saved to:", REPORT)