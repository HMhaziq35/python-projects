#!/usr/bin/env python3


def check_vulnerability(banner):
    if "dropbear" in banner.lower():
        print("Service: Dropbear SSH")
        print("Warning: Old version may be vulnerable")
    else:
        print("Service: Unknown")
        print("No known vulnerabilities found")


banner = input("Enter banner: ")
check_vulnerability(banner)
