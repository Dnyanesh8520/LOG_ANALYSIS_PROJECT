import re

PATTERN=r'(?P<ip>\S+) \S+ \S+ \[(?P<datetime>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d{3}) (?P<bytes>\d+)'


def parse_nginx_log_line(line):
    """
    Parses a single Nginx/Apache access log line.
    Returns a dict or None if malformed.
    """
    match = re.match(PATTERN, line)
    if not match:
        return None

    data = match.groupdict()
    data["status"]=int(data["status"])
    data["bytes"]=int(data["bytes"])
    return data

    





