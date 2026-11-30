# Vulnerability Checker

Takes a service banner you paste in and checks whether it mentions Dropbear, an SSH server. If it does, it warns that the version may be old.

## Run

```bash
python3 checker.py
```

Paste the banner when prompted.

## Notes

This is a simple keyword match, not a real vulnerability scanner. It only knows about one service.
