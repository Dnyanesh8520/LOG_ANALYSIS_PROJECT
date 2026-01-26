import argparse

from analyzer.reader import read_log_lines
from analyzer.parser import parse_log_line
from analyzer.analytics import count_errors_by_hour
from analyzer.alerts import detect_hourly_alerts
from analyzer.output import write_alerts_csv, write_alerts_json
from analyzer.nginx_parser import parse_nginx_log_line
from analyzer.nginx_analytics import top_failing_urls


def main():
    parser = argparse.ArgumentParser(description="Log Analytics & Alerting Tool")

    parser.add_argument("--log", required=True, help="Path to log file")
    parser.add_argument("--threshold", type=int, required=True, help="Error threshold per hour")

    parser.add_argument(
        "--export",
        choices=["none", "csv", "json", "both"],
        default="none",
        help="Export format"
    )

    parser.add_argument("--csv-out", help="CSV output file path")
    parser.add_argument("--json-out", help="JSON output file path")
    parser.add_argument("--top-urls", action="store_true",help="Option for showing failed urls")
    parser.add_argument("--top-n",type=int,default=5,help="Number of top failure urls to show")
    parser.add_argument("--type",type=str,choices=["nginx"],help="Type of logs entered currantly only nginx")

    args = parser.parse_args()

    # ---- Validate export options ----
    if args.export in ("csv", "both") and not args.csv_out:
        parser.error("--csv-out is required when export is csv or both")

    if args.export in ("json", "both") and not args.json_out:
        parser.error("--json-out is required when export is json or both")
    

    # ---- Read & parse logs ----
    raw_lines = read_log_lines(args.log)

    parsed_logs = []
    for line in raw_lines:
        if args.type == "nginx":
            record=parse_nginx_log_line(line)
            if record:
                parsed_logs.append(record)
        else:
            record = parse_log_line(line)
            if record:
                parsed_logs.append(record)

    # ---- Analytics ----
    if args.type == "nginx":
        #nginx_error_urls=top_failing_urls(record,args.top_n)
        # ---- Console output for nginx logs ----
        for url, count in top_failing_urls(parsed_logs,args.top_n):
            print(f"{url:<20} : {count}")

        
    else:
        error_counts = count_errors_by_hour(parsed_logs)
        alerts = detect_hourly_alerts(error_counts, args.threshold)
        # ---- Console output for non-nginx logs ----
        if not alerts:
            print("No alerts detected.")
        else:
            for alert in alerts:
                print("ALERT: High error rate detected")
                print(f"Hour: {alert['hour']}")
                print(f"Error count: {alert['count']}")
                print("-" * 30)

    
    

    # ---- Export output ----
    if args.export in ("csv", "both"):
        write_alerts_csv(alerts, args.csv_out)

    if args.export in ("json", "both"):
        write_alerts_json(alerts, args.json_out)


if __name__ == "__main__":
    main()
