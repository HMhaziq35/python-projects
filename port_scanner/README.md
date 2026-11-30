# Port Scanner

Checks ports 1 to 100 on a target IP address and prints the ones that accept a connection.

## Run

```bash
python3 scanner.py <IP>
```

Example: `python3 scanner.py 192.168.1.10`

## Notes

- Enter an IP address, not a hostname. A hostname that can't be resolved will stop the program with an error.
- Only scan hosts you own or have permission to test.
