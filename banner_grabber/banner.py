#!/usr/bin/env python3

import socket


def grab_banner(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)

    try:
        sock.connect((ip, port))
        banner = sock.recv(1024)
        return banner.decode(errors="ignore")
    except:
        return "No banner received"
    finally:
        sock.close()


ip = input("Enter Target IP: ")
port = int(input("Enter Port: "))

banner = grab_banner(ip, port)
print("\nBanner:")
print(banner)
