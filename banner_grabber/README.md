# Banner Grabber

Connects to an IP address and port, and shows the text the service sends back first (its banner). Banners often reveal the software and version a service runs.

## Run

```bash
python3 banner.py
```

You'll be asked for a target IP and port. Example: `192.168.1.10` and `22` for SSH.

If no banner is sent, the tool prints "No banner received."

## Notes

- Times out after 3 seconds.
- Only connect to hosts you're allowed to test.
