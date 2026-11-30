#!/usr/bin/env python3
import socket
import sys


def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((host, port))
    sock.close()

    if result == 0:
        return True
    else:
        return False


if len(sys.argv) < 2:
    print("Usage: pscan <IP>")
    sys.exit()

target = sys.argv[1]

print(f"Scanning {target}...")
print("-" * 30)

for port in range(1, 101):
    if scan_port(target, port):
        print(f"Port {port} is OPEN")
