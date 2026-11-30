# IP Tracker

Looks up the country, region, city, ISP, and approximate location for an IP address. If you leave the input blank, it uses your own public IP address.

## Run

```bash
python3 tracker.py
```

After the report, you can choose to save it to a text file.

## Notes

- Needs an internet connection.
- One of the lookup services is accessed over plain `http://`, so that traffic is not encrypted.
