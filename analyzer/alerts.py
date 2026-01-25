from collections import Counter
def detect_hourly_alerts(error_counts, threshold):
    """
    Takes Counter of errors per hour.
    Returns list of alert dictionaries.
    """
    out_list=[]
    for hour,count in error_counts.items():
        if count >threshold:
            out_list.append({"hour": hour, "count":count, "type": "HIGH_ERROR_RATE"})
    return(out_list)