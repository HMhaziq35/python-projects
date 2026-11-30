#!/usr/bin/env python3

import requests


def analyze_headers(url):
    response = requests.get(url)
    headers = response.headers
    print("\n=== Security Header Report ===")

    if "X-Frame-Options" in headers:
        print("X-Frame-Options: Present")
    else:
        print("X-Frame-Options: Missing")
    if "X-Content-Type-Options" in headers:
        print("X-Content-Type-Options: Present")
    else:
        print("X-Content-Type-Options: Missing")
    if "Content-Security-Policy" in headers:
        print("Content-Security-Policy: Present")
    else:
        print("Content-Security-Policy: Missing")
    if "Strict-Transport-Security" in headers:
        print("Strict-Transport-Security: Present")
    else:
        print("Strict-Transport-Security: Missing")


url = input("Enter URL: ")
analyze_headers(url)
