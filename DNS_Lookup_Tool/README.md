# DNS Lookup Tool

Looks up the IP addresses for a domain, tries to find each one's hostname, and saves a report.

## Run

```bash
python3 lookup.py
```

Enter a domain name, such as `example.com`. The report is saved in `reports/<domain>_report.txt`.

## Notes

- Domain names containing `/` will fail to save, because they're used in the report filename.
- The `reports/` folder contains sample reports from past runs.
