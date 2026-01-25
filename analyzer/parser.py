def parse_log_line(line):
    """
    Parses a single log line into a dictionary.
    Returns None if the line is malformed.
    """
    if not line or not line.strip():
        return None

    parts = line.strip().split()

    # Minimum valid format: DATE TIME LEVEL MESSAGE
    if len(parts) < 4:
        return None

    date = parts[0]
    time = parts[1]
    level = parts[2]
    message = " ".join(parts[3:])

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }
