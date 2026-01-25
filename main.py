import argparse

from analyzer.reader import read_log_lines
from analyzer.parser import parse_log_line
from analyzer.analytics import count_errors_by_hour
from analyzer.alerts import detect_hourly_alerts
from analyzer.output import write_alerts_csv, write_alerts_json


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
        record = parse_log_line(line)
        if record:
            parsed_logs.append(record)

    # ---- Analytics ----
    error_counts = count_errors_by_hour(parsed_logs)
    alerts = detect_hourly_alerts(error_counts, args.threshold)

    # ---- Console output ----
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
