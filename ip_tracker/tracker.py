#!/usr/bin/env python3

"""
=========================================
IP Tracker Professional
Author : Haziq
Version: 8.0
=========================================
"""

import requests
import pyfiglet
import ipaddress
import time
from datetime import datetime

# ---------- Colors ----------
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

# ---------- Banner ----------
print(CYAN)
print(pyfiglet.figlet_format("IP Tracker"))
print(RESET)

print("=" * 60)

# ---------- Date & Time ----------
now = datetime.now()
print(f"{BLUE}Date:{RESET} {now.strftime('%d-%m-%Y')}")
print(f"{BLUE}Time:{RESET} {now.strftime('%I:%M:%S %p')}")

print("=" * 60)

# ---------- Input ----------
ip = input("Enter IP Address (Leave blank for your Public IP): ")

# ---------- Get Public IP ----------
if ip == "":
    try:
        ip = requests.get("https://api.ipify.org").text
        print(f"\n{GREEN}Detected Public IP:{RESET} {ip}")
    except:
        print(f"{RED}Unable to detect Public IP{RESET}")
        exit()

# ---------- Validate IP ----------
try:
    ipaddress.ip_address(ip)
except ValueError:
    print(f"\n{RED}Invalid IP Address!{RESET}")
    exit()

# ---------- APIs ----------
apis = [f"http://ip-api.com/json/{ip}", f"https://ipwho.is/{ip}"]

data = None
response_time = 0

for api in apis:
    try:
        start = time.time()

        response = requests.get(api, timeout=5)

        end = time.time()

        response_time = (end - start) * 1000

        data = response.json()

        if "status" in data:
            if data["status"] == "success":
                break
            else:
                data = None

        elif "success" in data:
            if data["success"]:
                break
            else:
                data = None

    except:
        data = None

if data is None:
    print(f"\n{RED}Unable to retrieve IP information.{RESET}")
    exit()

# ---------- Read Data ----------

if "query" in data:
    ip_address = data.get("query", "N/A")
    country = data.get("country", "N/A")
    region = data.get("regionName", "N/A")
    city = data.get("city", "N/A")
    zip_code = data.get("zip", "N/A")
    timezone = data.get("timezone", "N/A")
    isp = data.get("isp", "N/A")
    org = data.get("org", "N/A")
    lat = data.get("lat", "N/A")
    lon = data.get("lon", "N/A")
    country_code = data.get("countryCode", "N/A")

else:
    ip_address = data.get("ip", "N/A")
    country = data.get("country", "N/A")
    region = data.get("region", "N/A")
    city = data.get("city", "N/A")
    zip_code = data.get("postal", "N/A")
    timezone = data.get("timezone", {}).get("id", "N/A")
    isp = data.get("connection", {}).get("isp", "N/A")
    org = data.get("connection", {}).get("org", "N/A")
    lat = data.get("latitude", "N/A")
    lon = data.get("longitude", "N/A")
    country_code = data.get("country_code", "N/A")

# ---------- Report ----------

print()
print("=" * 60)
print(f"{MAGENTA}              IP INFORMATION REPORT{RESET}")
print("=" * 60)

print(f"{YELLOW}Target IP      :{RESET} {ip_address}")
print(f"{YELLOW}Country        :{RESET} {country}")
print(f"{YELLOW}Country Code   :{RESET} {country_code}")
print(f"{YELLOW}Region         :{RESET} {region}")
print(f"{YELLOW}City           :{RESET} {city}")
print(f"{YELLOW}ZIP Code       :{RESET} {zip_code}")

print()

print(f"{YELLOW}ISP            :{RESET} {isp}")
print(f"{YELLOW}Organization   :{RESET} {org}")

print()

print(f"{YELLOW}Timezone       :{RESET} {timezone}")
print(f"{YELLOW}Latitude       :{RESET} {lat}")
print(f"{YELLOW}Longitude      :{RESET} {lon}")

print()

print(f"{GREEN}Response Time  :{RESET} {response_time:.2f} ms")

print("=" * 60)

# ---------- Save Report ----------
choice = input("\nSave report? (Y/N): ")

if choice.lower() == "y":

    filename = f"report_{ip_address.replace('.','_')}.txt"

    with open(filename, "w") as file:

        file.write("IP INFORMATION REPORT\n")
        file.write("=" * 50 + "\n")
        file.write(f"IP Address : {ip_address}\n")
        file.write(f"Country : {country}\n")
        file.write(f"Region : {region}\n")
        file.write(f"City : {city}\n")
        file.write(f"ZIP : {zip_code}\n")
        file.write(f"ISP : {isp}\n")
        file.write(f"Organization : {org}\n")
        file.write(f"Timezone : {timezone}\n")
        file.write(f"Latitude : {lat}\n")
        file.write(f"Longitude : {lon}\n")
        file.write(f"Response Time : {response_time:.2f} ms\n")

    print(f"\n{GREEN}Report saved as {filename}{RESET}")

print()
print("=" * 60)
print(f"{CYAN}Powered by Haziq - CyberLab{RESET}")
print("Version 8.0")
print("=" * 60)
