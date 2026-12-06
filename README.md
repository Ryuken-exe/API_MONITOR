<div align="center">
 
# 🩺 API Monitor
 
### *A pulse check for the APIs you depend on.*
 
Concurrent health checks · live terminal dashboard · persistent JSON history
 
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Requests](https://img.shields.io/badge/HTTP-requests-2ea44f)
![Rich](https://img.shields.io/badge/UI-rich-8A2BE2)
![Concurrency](https://img.shields.io/badge/Concurrency-ThreadPoolExecutor-orange)
![Status](https://img.shields.io/badge/status-active-brightgreen)
 
</div>
 
---
 
## ✨ What is this?
 
**API Monitor** is a lightweight command-line tool that pings a list of HTTP endpoints, tells you whether each one is healthy, how fast it answered, and *why* it failed if it didn't. Every run is rendered as a colourful dashboard in your terminal and appended to a JSON history file, so you can look back at how your services behaved over time.
 
No servers. No databases. No setup headaches. Edit one list, run one command.
 
---
 
## 🎯 Features
 
| | Feature | Details |
|---|---|---|
| ⚡ | **Concurrent checks** | All endpoints are probed in parallel with a thread pool, so 3 APIs or 30 take roughly the time of the slowest one. |
| 🎨 | **Rich terminal dashboard** | Summary metrics table plus a per-API detail table, colour-coded green/red. |
| 🔁 | **Continuous mode** | Re-runs automatically on an interval until you press `Ctrl+C`. Or switch to single-shot mode. |
| 🧠 | **Smart classification** | Each response is sorted into `2xx / 3xx / 4xx / 5xx` with a human-readable reason. |
| 🐢 | **Speed grading** | Responses are rated `Good`, `Normal` or `Very Slow` based on latency. |
| 🛡️ | **Failure-aware** | Timeouts, DNS/connection errors, redirect loops and invalid URLs are caught and reported, never crash the run. |
| 📊 | **Built-in analytics** | Uptime %, healthy/failed counts, and average / min / max response time per run. |
| 🗂️ | **History + logs** | Every run is saved to `output/history.json` and logged to `logs/monitor.log`. |
 
---
 
## 🖥️ What you'll see
 
```text
╭──────────────────────────────╮
│ API HEALTH MONITORING SYSTEM │
╰──────────────────────────────╯
[OK] JSONPlaceholder - UP
[OK] GitHub - UP
[OK] Google - UP
 
        API Monitoring Dashboard
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃ Metric            ┃        Value ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ Total APIs        │            3 │
│ Healthy APIs      │            3 │
│ Failed APIs       │            0 │
│ Uptime            │       100.0% │
│ Average Response  │      xxx ms  │
│ Execution Time    │ x.xx seconds │
└───────────────────┴──────────────┘
```
 
*(Illustrative output. Actual values and styling depend on your run.)*
 
---
 
## 🚀 Quick start
 
```bash
# 1. Clone / unzip the project, then enter it
cd API_MONITOR
 
# 2. (Optional) create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
 
# 3. Install dependencies
pip install -r requirements.txt
 
# 4. Run it
python main.py
```
 
Stop continuous monitoring any time with **`Ctrl + C`**.
 
---
 
## ⚙️ Configuration
 
Everything lives in [`config.py`](config.py):
 
```python
APIS = [
    ("Google",          "https://www.google.com"),
    ("GitHub",          "https://api.github.com"),
    ("JSONPlaceholder", "https://jsonplaceholder.typicode.com/posts/1"),
]
 
TIMEOUT               = 5      # seconds to wait per request
MAX_WORKERS           = 5      # parallel threads
MONITOR_INTERVAL      = 30     # seconds between runs (continuous mode)
CONTINUOUS_MONITORING = True   # False = run once and exit
 
HISTORY_FILE = "output/history.json"
LOG_FILE     = "logs/monitor.log"
```
 
**Add your own API** by appending a `("Name", "https://your-url")` tuple to `APIS`. That's it.
 
---
 
## 🔬 How it decides health
 
**Status**
 
| HTTP result | Status shown |
|---|---|
| `2xx` | 🟢 `Up` |
| `3xx` | 🟡 `Redirect` |
| `4xx` | 🔴 `Client Error` |
| `5xx` | 🔴 `Server Error` |
| No response (timeout, DNS, refused, bad URL) | 🔴 `Down` |
 
**Speed**
 
| Latency | Rating |
|---|---|
| ≤ 200 ms | 🚀 `Good` |
| ≤ 500 ms | 🙂 `Normal` |
| > 500 ms | 🐢 `Very Slow` |
 
**Failure reasons** reported when a request can't complete: `Invalid URL`, `Request Timeout`, `Too Many Redirects`, `Connection Failed`, `Request Failed`.
 
---
 
## 🏗️ Architecture
 
```mermaid
flowchart LR
    A[config.py<br/>APIS list] --> B[main.py<br/>ThreadPoolExecutor]
    B --> C[monitor/api_checker.py<br/>HTTP GET + classify]
    C --> D[monitor/url_validator.py<br/>URL sanity check]
    B --> E[monitor/analytics.py<br/>uptime & latency stats]
    E --> F[Rich dashboard]
    B --> G[storage/json_handler.py<br/>append history]
    G --> H[(output/history.json)]
    B --> I[(logs/monitor.log)]
```
 
### 📁 Project structure
 
```text
API_MONITOR/
├── main.py                 # Entry point: orchestration, dashboard, loop
├── config.py               # All settings in one place
├── requirements.txt
│
├── monitor/
│   ├── api_checker.py      # Sends requests, classifies status & speed
│   ├── url_validator.py    # Validates scheme, host and port
│   └── analytics.py        # Uptime and response-time statistics
│
├── storage/
│   └── json_handler.py     # Appends each run to the JSON history
│
├── output/history.json     # Timestamped record of every run
├── logs/monitor.log        # Plain-text activity log
│
├── notes/                  # Learning notes (Python, JSON, requests, shell)
│   └── Hinglish_notes/     # Same topics explained in Hinglish
└── shortcuts/              # VS Code shortcut cheat sheet
```
 
---
 
## 🗃️ Data format
 
Each run appends one record to `output/history.json`:
 
```json
{
  "timestamp": "2026-12-04T00:44:30.795007+00:00",
  "apis": [
    {
      "api_name": "GitHub",
      "api_url": "https://api.github.com",
      "status_code": 200,
      "response_time_ms": 718.47,
      "http_category": "2xx",
      "http_reason": "Successful",
      "speed_status": "Very Slow",
      "status": "Up"
    }
  ]
}
```
 
Timestamps are stored in UTC (ISO 8601), which makes the file easy to feed into charts, scripts or other tools.
 
---
 
## 📚 Learning notes included
 
This project doubles as a study journal. The [`notes/`](notes) folder contains write-ups on:
 
- Python fundamentals
- Working with JSON
- The `requests` library
- Scheduling
- Introduction to `rich`
- PowerShell terminal shortcuts
 
Many are also available in **Hinglish** under [`notes/Hinglish_notes/`](notes/Hinglish_notes).
 
---
 
## 🛠️ Built with
 
- [**requests**](https://requests.readthedocs.io/) for HTTP calls
- [**rich**](https://github.com/Textualize/rich) for the terminal UI
- **concurrent.futures** for parallel checking
- **logging**, **json**, **urllib** from the standard library
 
---
 
## 🗺️ Ideas for the future
 
- [ ] Email / Telegram / Slack alerts when an API goes down
- [ ] Uptime trend charts generated from `history.json`
- [ ] Per-endpoint expected status codes and custom headers
- [ ] CLI flags (`--once`, `--interval`) instead of editing config
- [ ] Docker image for always-on monitoring
 
---
 
<div align="center">
 
**Built with curiosity, one `GET` request at a time.** 🌐
 
</div>
 
