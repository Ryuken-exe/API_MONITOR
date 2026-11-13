# Copilot Findings & Build Checklist

## Current Project Assessment

- [x] Basic API monitoring prototype exists.
- [x] Terminal dashboard exists.
- [x] HTTP status categories are partially implemented.
- [x] JSON output file exists.
- [ ] Reliable production-ready monitoring system is complete.
- [ ] Automatic monitoring scheduler is complete.
- [ ] Monitoring history and uptime system is complete.
- [ ] Automated tests are complete.
- [ ] Production deployment is complete.

## Findings in the Current Code

- [ ] Prevent JSON results from being overwritten on every save.
- [ ] Add monitoring history instead of saving only the latest cycle.
- [ ] Replace the repeat/close prompt with automatic interval-based monitoring.
- [ ] Add configurable monitoring interval.
- [ ] Add cycle number and UTC timestamp to every monitoring cycle.
- [ ] Handle `Ctrl+C` gracefully without an unnecessary traceback.
- [x] Ensure one failed API does not stop other APIs or future cycles.
- [ ] Add total, Up, Down, and slow API counts after every cycle.
- [ ] Add timestamps to every API check.
- [ ] Calculate total checks, successful checks, failed checks, and uptime percentage.
- [ ] Track response-time history and calculate average, minimum, and maximum values.
- [ ] Detect consistently slow APIs rather than only one slow response.
- [ ] Store response time as a numeric value instead of a formatted string.
- [ ] Capture the actual HTTP reason phrase such as `OK` or `Not Found`.
- [x] Keep API health, HTTP category, and response-speed status separate.
- [ ] Define and consistently apply the redirect (`3xx`) health policy.
- [ ] Make timeout and slow-response thresholds configurable.
- [ ] Distinguish timeout, invalid URL, DNS, connection, SSL, and other request errors.
- [x] Add clear failure messages to failed request results.
- [x] Validate URL format and allow only supported `http` and `https` schemes.
- [x] Handle unexpected status codes safely.
- [x] Handle invalid menu input without terminating the application.
- [ ] Handle missing, corrupted, unreadable, and permission-denied JSON files.
- [ ] Create the output directory automatically.
- [ ] Resolve file paths independently of the current working directory.
- [ ] Use UTF-8 encoding for JSON reads and writes.
- [ ] Consider atomic JSON writes to reduce data-loss risk.
- [ ] Rename inconsistent fields such as `Http http_category`.
- [ ] Replace broad outer exception handling with focused exception handling.
- [ ] Add logging for monitoring start, cycles, API results, failures, and unexpected errors.
- [ ] Add unit tests for successful responses, HTTP errors, timeouts, invalid URLs, and connection failures.
- [ ] Add tests for dashboard counts and uptime calculations.
- [ ] Add a configuration file or environment variables.
- [x] Add `requirement.txt` or an equivalent dependency manifest.
- [ ] Add a `README.md` with setup, configuration, execution, and example output.

## Recommended Build Phases

### Phase 1 - Core Reliability

- [ ] Define the `Up` and `Down` health policy.
- [ ] Separate network failures from HTTP failures.
- [ ] Add status-category and reason-phrase handling.
- [ ] Add URL validation and configurable timeout.
- [ ] Add configurable slow-response thresholds.
- [ ] Improve focused exception handling.
- [ ] Make JSON file handling safe and history-preserving.

### Phase 2 - Automatic Monitoring

- [ ] Run checks automatically at a fixed interval.
- [ ] Make the interval configurable.
- [ ] Display cycle number and timestamp.
- [ ] Add graceful keyboard interruption.
- [x] Continue monitoring after individual API failures.
- [ ] Display a summary after every cycle.

### Phase 3 - History and Dashboard

- [ ] Store every check with a UTC timestamp.
- [ ] Add a unique identifier for each monitored API.
- [ ] Maintain versioned JSON history.
- [ ] Calculate per-API uptime.
- [ ] Track consecutive failures and recovery.
- [ ] Calculate response-time statistics.
- [ ] Add history inspection and export options.
- [ ] Show last checked time, availability, and fastest/slowest APIs.

### Phase 4 - Code Quality

- [ ] Separate runner, monitoring, scheduling, storage, configuration, and reporting.
- [ ] Add type hints and docstrings to public functions.
- [ ] Remove unused imports and duplicated logic.
- [ ] Add logging configuration.
- [ ] Add mocked unit tests.
- [ ] Add workflow/integration tests.
- [ ] Document installation and usage.

Suggested structure:

```text
app/
├── main.py
├── monitor.py
├── scheduler.py
├── storage.py
├── config.py
├── reporting.py
└── models.py
```

### Phase 5 - Advanced Features

- [ ] Support GET, POST, PUT, and DELETE requests.
- [ ] Support custom headers and request parameters.
- [ ] Add safe authentication and secret management.
- [ ] Consider connection reuse with `requests.Session()`.
- [ ] Add bounded concurrent checks after sequential monitoring is stable.
- [ ] Add email or Telegram alerts for failures and recovery.
- [ ] Generate monitoring summary reports.

### Phase 6 - Production Expansion

- [ ] Expose status and history through FastAPI.
- [ ] Plan and implement PostgreSQL storage.
- [ ] Add FastAPI endpoint tests.
- [ ] Add Docker and Docker Compose support.
- [ ] Verify the project on Linux.
- [ ] Add Bash helper scripts.
- [ ] Set up a clean GitHub project structure.
- [ ] Deploy the monitoring service.
- [ ] Verify scheduled checks after deployment.

## Recommended Implementation Order

1. [ ] Make `module.py` reliable.
2. [ ] Add safe JSON history storage.
3. [ ] Add automatic scheduling.
4. [ ] Add uptime and response-time calculations.
5. [ ] Add tests.
6. [ ] Add configuration management.
7. [ ] Refactor the project into clear modules.
8. [ ] Add README and dependency documentation.
9. [ ] Add FastAPI and PostgreSQL only after the JSON workflow is stable.

## Scope Guidance

- [ ] Do not start with FastAPI, PostgreSQL, or Docker.
- [ ] Complete reliability and data safety before advanced features.
- [ ] Test every task before marking it complete.
- [ ] Keep monitoring logic independent from the CLI and future FastAPI service.
