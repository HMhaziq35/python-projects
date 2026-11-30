# ==========================================================
# Project 7 - DNS Lookup Tool
# Final Version
# Author: Haziq
# ==========================================================

import socket
import datetime
import time
import os
import pyfiglet

# ===============================
# ANSI Colors
# ===============================

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

# ===============================
# Reports Folder
# ===============================

os.makedirs("reports", exist_ok=True)

# ===============================
# Banner
# ===============================

print(CYAN)
print(pyfiglet.figlet_format("DNS Lookup"))
print(RESET)

print("=" * 60)
print("Professional DNS Lookup Tool")
print("=" * 60)

# ===============================
# Time
# ===============================

scan_time = datetime.datetime.now()

print(f"\n{YELLOW}Scan Time : " f"{scan_time.strftime('%Y-%m-%d %H:%M:%S')}{RESET}")

# ===============================
# User Input
# ===============================

domain = input(f"\n{BLUE}Enter Domain Name : {RESET}").strip()

if not domain:

    print(f"\n{RED}Domain cannot be empty!{RESET}")
    exit()

# ===============================
# Lookup
# ===============================

try:

    start = time.perf_counter()

    results = socket.getaddrinfo(domain, None)

    end = time.perf_counter()

    elapsed = end - start

    unique_ips = set()

    report_file = f"reports/{domain}_report.txt"

    with open(report_file, "w") as report:

        report.write("=" * 60 + "\n")
        report.write("DNS LOOKUP REPORT\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Domain : {domain}\n")
        report.write(f"Scan Time : {scan_time}\n\n")

        print(f"\n{GREEN}Lookup Successful!{RESET}")

        print("=" * 60)

        print(f"{MAGENTA}Domain : {domain}{RESET}")

        print("=" * 60)

        for result in results:

            family = result[0]
            socktype = result[1]
            protocol = result[2]
            address = result[4][0]

            if address in unique_ips:
                continue

            unique_ips.add(address)

            if family == socket.AF_INET:

                version = "IPv4"

            elif family == socket.AF_INET6:

                version = "IPv6"

            else:

                version = "Unknown"

            try:

                hostname = socket.gethostbyaddr(address)[0]

            except socket.herror:

                hostname = "Not Available"

            print(f"{GREEN}IP Address : {address}{RESET}")

            print(f"{BLUE}Hostname   : {hostname}{RESET}")

            print(f"{YELLOW}Version    : {version}{RESET}")

            print(f"{MAGENTA}Socket Type: {socktype}{RESET}")

            print(f"{CYAN}Protocol   : {protocol}{RESET}")

            print("-" * 60)

            report.write(f"IP Address : {address}\n")

            report.write(f"Hostname : {hostname}\n")

            report.write(f"Version : {version}\n")

            report.write(f"Socket Type : {socktype}\n")

            report.write(f"Protocol : {protocol}\n")

            report.write("-" * 60 + "\n")

        report.write(f"\nTotal Addresses : {len(unique_ips)}\n")

        report.write(f"Lookup Time : {elapsed:.6f} seconds\n")

    print("=" * 60)

    print(f"{GREEN}Total Addresses : " f"{len(unique_ips)}{RESET}")

    print(f"{GREEN}Lookup Time : " f"{elapsed:.6f} seconds{RESET}")

    print(f"{CYAN}Report Saved : {report_file}{RESET}")

except socket.gaierror:

    print(f"\n{RED}Invalid domain or DNS lookup failed.{RESET}")

except KeyboardInterrupt:

    print(f"\n{RED}Program Interrupted.{RESET}")
