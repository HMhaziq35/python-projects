# Web Header Analyzer

Fetches a web page and reports whether four security headers are present:

- X-Frame-Options
- X-Content-Type-Options
- Content-Security-Policy
- Strict-Transport-Security

## Run

```bash
python3 analyzer.py
```

Enter a full URL, such as `https://example.com`.

## Notes

Missing headers aren't always a vulnerability, but they are a common hardening gap.
