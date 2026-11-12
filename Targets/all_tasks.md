# API Monitoring & Alert System --- All Tasks

> Updated project checklist. Previously completed tasks have been
> replaced with new development tasks. Tick each item only after
> implementing and testing it.

## 1. Monitoring Engine --- Reliability & Accuracy

-   [ ] 1. Add an explicit HTTP status-code range check for `500–599`
    and an `Unknown Status` fallback for unexpected values.
-   [ ] 2. Separate API health (`Up` / `Down`) from HTTP status category
    and response-speed classification.
-   [ ] 3. Capture the server's HTTP reason phrase (for example, `OK` or
    `Not Found`) separately from the status category.
-   [ ] 4. Decide how redirects (`3xx`) should affect API health; make
    the policy clear and consistent.
-   [ ] 5. Add a configurable response-time threshold for identifying
    slow APIs instead of hard-coding thresholds inside the function.
-   [ ] 6. Include a clear failure message for each failed request while
    keeping timeout, invalid URL, connection, and other request errors
    distinguishable.
-   [ ] 7. Check edge cases such as unexpected status codes and
    malformed or unsupported input values.

## 2. Monitoring Runner --- Scheduling & Control

-   [ ] 8. Run monitoring automatically at a fixed interval without
    asking the user to repeat each cycle.
-   [ ] 9. Make the monitoring interval configurable by the user.
-   [ ] 10. Show the monitoring cycle number and the timestamp of each
    cycle.
-   [ ] 11. Add a graceful way to stop monitoring with a keyboard
    interrupt, without showing an unnecessary traceback.
-   [ ] 12. Keep one API failure from stopping the remaining APIs or
    future monitoring cycles.
-   [ ] 13. Display a short summary after every cycle, including total,
    Up, Down, and slow APIs.

## 3. Uptime & Monitoring History

-   [ ] 14. Record a timestamp for every API check.
-   [ ] 15. Maintain monitoring history instead of overwriting the
    previous results.
-   [ ] 16. Calculate uptime percentage for each API using its recorded
    checks.
-   [ ] 17. Show total checks, successful checks, failed checks, and
    uptime percentage per API.
-   [ ] 18. Track response-time history so average, minimum, and maximum
    response times can be calculated.
-   [ ] 19. Identify APIs whose response time is consistently slow, not
    just slow in one check.
-   [ ] 20. Decide how to handle missing or unavailable response-time
    values in uptime and performance calculations.

## 4. Data Storage --- JSON First, Database Later

-   [ ] 21. Make the output directory creation and file-path handling
    reliable.
-   [ ] 22. Prevent accidental loss of historical data when saving new
    monitoring results.
-   [ ] 23. Separate the logic for collecting results from the logic for
    saving results.
-   [ ] 24. Add a way to load and inspect previously saved monitoring
    history.
-   [ ] 25. Plan a PostgreSQL schema for APIs and monitoring records.
-   [ ] 26. Move monitoring-history storage from JSON to PostgreSQL when
    the JSON workflow is stable.

## 5. Code Quality, Testing & Operations

-   [ ] 27. Rename variables and dictionary keys consistently using
    clear Python naming conventions.
-   [ ] 28. Replace broad outer exception handling with focused handling
    at the operation where an error can occur.
-   [ ] 29. Add logging for monitoring starts, API results, failures,
    and unexpected errors.
-   [ ] 30. Add unit tests for successful responses, HTTP errors,
    timeouts, invalid URLs, and connection failures.
-   [ ] 31. Test dashboard counts and uptime calculations with known
    sample results.
-   [ ] 32. Add a configuration file or environment variables for API
    URLs, intervals, and thresholds.
-   [ ] 33. Add a `README.md` explaining setup, configuration,
    execution, and example output.

## 6. Next Project Milestones

-   [ ] 34. Refactor the project into clear modules for monitoring,
    scheduling, storage, configuration, and reporting.
-   [ ] 35. Introduce OOP gradually where it makes the monitoring
    components easier to manage.
-   [ ] 36. Build a FastAPI service to expose API status and
    monitoring-history endpoints.
-   [ ] 37. Add PostgreSQL integration through a suitable Python
    database toolkit.
-   [ ] 38. Add automated tests for the FastAPI endpoints.
-   [ ] 39. Add email or Telegram alerts when an API goes Down or
    recovers.
-   [ ] 40. Add Docker and Docker Compose support.
-   [ ] 41. Run the project in a Linux environment and add basic Bash
    scripts for common operations.
-   [ ] 42. Set up Git/GitHub version control with a clean project
    structure and documentation.
-   [ ] 43. Deploy the monitoring service and verify that scheduled
    checks continue running.

## Current Focus

-   [ ] Complete automatic fixed-interval monitoring.
-   [ ] Then implement timestamped monitoring history.
-   [ ] Then calculate uptime percentage from that history.

> Note: These are new follow-up tasks replacing the previously checked
> items. The earlier completed work is not marked as pending here; this
> file is now a forward-looking checklist.
