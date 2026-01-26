# 🔍 Log Analyzer – Python Log Analytics & Alerting CLI

A **production-style Python CLI tool** for analyzing application logs and Nginx/Apache access logs.

Built to demonstrate **real-world backend / SRE skills**:
- Log parsing
- Error analytics
- Alerting
- Command-line tooling
- Clean, modular architecture

---

## ✨ Key Features

### 📄 Application Log Analytics
- Parse structured application logs
- Aggregate errors per hour
- Detect high error-rate alerts
- Export alerts to **CSV / JSON**

### 🌐 Nginx / Apache Log Analytics
- Parse real **Combined Log Format** using regex
- Detect **5xx server errors**
- Identify **top failing URLs**
- Configurable Top-N analysis

### 🛠 Engineering Quality
- Modular, package-based design
- Pure, testable functions
- Defensive parsing (malformed logs handled safely)
- CLI interface via `argparse`
- Automation-ready (cron, CI/CD, Airflow)

---

## 📂 Project Structure
        log_analyzer/
        │
        ├── analyzer/
        │ ├── init.py
        │ ├── reader.py # File reading
        │ ├── parser.py # Application log parser
        │ ├── analytics.py # App log analytics
        │ ├── alerts.py # Alert detection
        │ ├── output.py # CSV / JSON exporters
        │ ├── nginx_parser.py # Nginx log parser (regex)
        │ └── nginx_analytics.py # Nginx analytics
        │
        ├── sample_logs/
        │ ├── access.log
        │ └── nginx_access.log
        │
        ├── main.py # CLI entry point
        └── README.md


---

## 🧩 Supported Log Formats

### Application Logs
YYYY-MM-DD HH:MM:SS LEVEL message
Example:
2026-01-22 10:15:23 ERROR Database timeout


---

### Nginx / Apache Access Logs (Combined Log Format)
127.0.0.1 - - [22/Jan/2026:10:15:23 +0530] "GET /api/login HTTP/1.1" 500 1234


---

## ⚙️ Installation

### Prerequisites
- Python **3.9+**
- No external dependencies (standard library only)

### Clone Repository
```bash
git clone <your-repo-url>
cd log_analyzer


### ▶️ Usage

Run the CLI via main.py

🔹 Application Log Analysis
Detect hourly error alerts
python main.py \
  --log sample_logs/access.log \
  --type app \
  --threshold 3

Export alerts to CSV
python main.py \
  --log sample_logs/access.log \
  --type app \
  --threshold 3 \
  --export csv \
  --csv-out alerts.csv

Export alerts to JSON
python main.py \
  --log sample_logs/access.log \
  --type app \
  --threshold 3 \
  --export json \
  --json-out alerts.json

Export both CSV and JSON
python main.py \
  --log sample_logs/access.log \
  --type app \
  --threshold 3 \
  --export both \
  --csv-out alerts.csv \
  --json-out alerts.json

🔹 Nginx / Apache Log Analysis

Detect top failing URLs (5xx errors)
python main.py \
  --log sample_logs/nginx_access.log \
  --type nginx \
  --top-urls \
  --top-n 5

Example Output
Top failing URLs (5xx):
/api/login               : 5
/api/user                : 2
/api/payment             : 1

🧠 Design Philosophy

Regex-based parsing for correctness with real log formats
Counter-based aggregation for performance and clarity
Separation of concerns for maintainability
Pure analytics logic separated from I/O
CLI-first design for automation and scripting

🧪 Error Handling & Safety

Malformed log lines are ignored safely
Missing fields do not crash the program
Invalid CLI usage fails fast with clear error messages

📌 Use Cases

Incident investigation
Backend error analysis
SRE / platform tooling
Log analytics learning project
Interview portfolio demonstration

🚀 Roadmap / Future Enhancements

Export top failing URLs to CSV / JSON
Time-window failure analysis (per minute)
Latency and slow-endpoint detection
Dockerized deployment
Full pytest test suite
Installable CLI (pip install)

👤 Author Notes

This project demonstrates job-ready Python engineering practices:
Real log parsing
Analytics pipelines
CLI tooling
Clean, maintainable architecture
Ideal for backend, platform, and SRE roles.
