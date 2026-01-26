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
    parser.add_argument("--type", required=True, choices=["nginx", "app"], help="Log type")
    parser.add_argument("--threshold", type=int, help="Error threshold per hour")

    parser.add_argument(
        "--export",
        choices=["none", "csv", "json", "both"],
        default="none",
        help="Export format (app logs only)"
    )

    parser.add_argument("--csv-out", help="CSV output file path")
    parser.add_argument("--json-out", help="JSON output file path")

    parser.add_argument("--top-urls", action="store_true", help="Show top failing URLs (nginx)")
    parser.add_argument("--top-n", type=int, default=5, help="Number of URLs to show")

    args = parser.parse_args()

    # ---- Read logs ----
    raw_lines = read_log_lines(args.log)

    parsed_logs = []
    for line in raw_lines:
        if args.type == "nginx":
            record = parse_nginx_log_line(line)
        else:
            record = parse_log_line(line)

        if record:
            parsed_logs.append(record)

    # ---- NGINX ANALYTICS ----
    if args.type == "nginx":
        if not args.top_urls:
            print("No nginx analytics selected. Use --top-urls.")
            return

        results = top_failing_urls(parsed_logs, args.top_n)

        if not results:
            print("No failing URLs detected.")
            return

        print("Top failing URLs (5xx):")
        for url, count in results:
            print(f"{url:<25} : {count}")

        return  # nginx path ends here

    # ---- APP LOG ANALYTICS ----
    if args.threshold is None:
        parser.error("--threshold is required for app logs")

    error_counts = count_errors_by_hour(parsed_logs)
    alerts = detect_hourly_alerts(error_counts, args.threshold)

    if not alerts:
        print("No alerts detected.")
    else:
        for alert in alerts:
            print("ALERT: High error rate detected")
            print(f"Hour: {alert['hour']}")
            print(f"Error count: {alert['count']}")
            print("-" * 30)

    # ---- Export alerts (app logs only) ----
    if args.export in ("csv", "both"):
        if not args.csv_out:
            parser.error("--csv-out required for CSV export")
        write_alerts_csv(alerts, args.csv_out)

    if args.export in ("json", "both"):
        if not args.json_out:
            parser.error("--json-out required for JSON export")
        write_alerts_json(alerts, args.json_out)


if __name__ == "__main__":
    main()
