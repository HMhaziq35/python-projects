#!/usr/bin/env python3

"""
HTTP Status Checker
Author: Haziq
Version: 5.0
"""

import requests

# ===== Terminal Colors =====
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

url = input("Enter URL: ")

try:
    response = requests.get(url, timeout=5)

    status = response.status_code
    response_time = response.elapsed.total_seconds() * 1000

    status_messages = {
        200: "OK",
        301: "Moved Permanently",
        302: "Found (Redirect)",
        400: "Bad Request",
        401: "Unauthorized",
        403: "Forbidden",
        404: "Not Found",
        500: "Internal Server Error",
        503: "Service Unavailable",
    }

    # Determine Category
    if 100 <= status <= 199:
        category = "Informational"
        color = BLUE

    elif 200 <= status <= 299:
        category = "Success"
        color = GREEN

    elif 300 <= status <= 399:
        category = "Redirect"
        color = CYAN

    elif 400 <= status <= 499:
        category = "Client Error"
        color = YELLOW

    elif 500 <= status <= 599:
        category = "Server Error"
        color = RED

    else:
        category = "Unknown"
        color = RESET

    meaning = status_messages.get(status, "Unknown Status Code")

    print()
    print("=" * 45)
    print("        HTTP STATUS REPORT")
    print("=" * 45)

    print(f"Status Code   : {color}{status}{RESET}")
    print(f"Meaning       : {meaning}")
    print(f"Category      : {color}{category}{RESET}")
    print(f"Response Time : {response_time:.2f} ms")

    print("=" * 45)

except requests.exceptions.MissingSchema:
    print(f"\n{RED}Error: Invalid URL!{RESET}")
    print("Example: https://google.com")

except requests.exceptions.ConnectionError:
    print(f"\n{RED}Error: Could not connect to the website.{RESET}")

except requests.exceptions.Timeout:
    print(f"\n{RED}Error: The request timed out.{RESET}")

except Exception as e:
    print(f"\n{RED}Unexpected Error:{RESET}")
    print(e)
