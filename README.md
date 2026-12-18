# Personal Firewall (Python)

A small Python demo of **rule-based port filtering**, the core idea behind a firewall: check a port against a block list, then allow or deny it.

## How it works

- A list of blocked ports is defined (`21` FTP, `23` Telnet, `25` SMTP).
- The script checks a test port (`8080`) against that list.
- Blocked ports print **Access Denied**; all others print **Access Allowed**, with a timestamp.

## Tools used

- Python 3
- `socket` and `datetime` modules

## Run it

```bash
python firewall.py
```

Change `port` in `firewall.py` to test other ports, or edit `blocked_ports` to change the rules.

## Screenshot

![Firewall output](screenshot.png)

## What I learned

- How firewalls allow or block traffic using rules
- Why risky legacy ports such as FTP and Telnet are commonly blocked
- The basics of network security filtering

## Next steps

- Monitor real incoming connections instead of a single test port
- Load rules from a config file
- Log blocked attempts to a file
