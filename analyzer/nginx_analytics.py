from collections import Counter


def top_failing_urls(parsed_logs, top_n=5):
    """
    Takes parsed nginx logs.
    Returns a list of (url, count) tuples for 5xx errors.
    """
    counter = Counter()

    for log in parsed_logs:
        status = log.get("status")
        path = log.get("path")

        if status is None or path is None:
            continue

        if 500 <= status < 600:
            counter[path] += 1

    return counter.most_common(top_n)
