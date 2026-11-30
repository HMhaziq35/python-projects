# Python Security Tools

Seven small Python tools I built while learning penetration testing. Each one lives in its own folder with its own README.

| Tool | What it does |
|---|---|
| [banner_grabber](banner_grabber/) | Shows the banner a service sends when you connect to an IP and port |
| [DNS_Lookup_Tool](DNS_Lookup_Tool/) | Looks up a domain's IP addresses and hostnames, and saves a report |
| [http_status_checker](http_status_checker/) | Shows a website's HTTP status code and response time |
| [ip_tracker](ip_tracker/) | Shows location and ISP details for an IP address |
| [port_scanner](port_scanner/) | Checks ports 1–100 on a target and lists the open ones |
| [vuln_checker](vuln_checker/) | Checks a service banner for a known-old SSH version (a simple keyword check) |
| [web_header_analyzer](web_header_analyzer/) | Checks whether a website sends four key security headers |

## Setup

Requires Python 3.

```bash
pip install -r requirements.txt
```

## Responsible use

Only use these tools on systems you own or have written permission to test. Scanning or probing other people's systems without permission can be illegal.

## Status

These are learning projects. They are not production tools and have limited error handling.
