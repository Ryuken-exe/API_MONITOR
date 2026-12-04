
import os
import time
import logging

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from config import (
    APIS,
    TIMEOUT,
    MAX_WORKERS,
    MONITOR_INTERVAL,
    CONTINUOUS_MONITORING,
    HISTORY_FILE,
    LOG_FILE
)

from monitor.api_checker import check_api
from monitor.analytics import calculate_analytics
from storage.json_handler import save_api


console = Console()


# Logging configuration
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Concurrent API checking
def run_monitoring():

    results = []

    console.print(
        Panel(
            "[bold cyan]API HEALTH MONITORING SYSTEM[/bold cyan]",
            expand=False
        )
    )

    start_time = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=MAX_WORKERS
    ) as executor:

        futures = {
            executor.submit(
                check_api,
                api_name,
                url,
                TIMEOUT
            ): api_name

            for api_name, url in APIS
        }

        for future in as_completed(futures):

            api_name = futures[future]

            try:
                result = future.result()
                results.append(result)

                if result["status"] == "Up":
                    console.print(
                        f"[green]✔ {api_name} - UP[/green]"
                    )

                else:
                    console.print(
                        f"[red]✘ {api_name} - {result['status']}[/red]"
                    )

                logging.info(
                    "%s: %s",
                    api_name,
                    result["status"]
                )

            except Exception as error:

                logging.exception(
                    "Unexpected error while checking %s",
                    api_name
                )

                console.print(
                    f"[red]Error checking {api_name}: {error}[/red]"
                )

    execution_time = round(
        time.perf_counter() - start_time, 2
    )

    # Analytics
    analytics = calculate_analytics(results)

    # Dashboard
    console.print("\n")

    dashboard = Table(
        title="API Monitoring Dashboard",
        show_header=True,
        header_style="bold cyan"
    )

    dashboard.add_column("Metric")
    dashboard.add_column("Value", justify="right")

    dashboard.add_row("Total APIs", str(analytics["total"]))
    dashboard.add_row("Healthy APIs", str(analytics["up"]))
    dashboard.add_row("Failed APIs", str(analytics["failed"]))
    dashboard.add_row("Uptime", f"{analytics['uptime']}%")
    dashboard.add_row(
        "Average Response",
        f"{analytics['average_response']} ms"
    )
    dashboard.add_row(
        "Minimum Response",
        f"{analytics['minimum_response']} ms"
    )
    dashboard.add_row(
        "Maximum Response",
        f"{analytics['maximum_response']} ms"
    )
    dashboard.add_row(
        "Execution Time",
        f"{execution_time} seconds"
    )

    console.print(dashboard)

    # API details
    details = Table(
        title="API Execution Details",
        header_style="bold cyan"
    )

    details.add_column("API Name")
    details.add_column("Status")
    details.add_column("HTTP Code")
    details.add_column("Response Time")
    details.add_column("Speed")
    details.add_column("Reason")

    for api in results:

        status = api["status"]

        if status == "Up":
            status_text = "[green]UP[/green]"
        else:
            status_text = f"[red]{status}[/red]"

        details.add_row(
            api["api_name"],
            status_text,
            str(api["status_code"]),
            f"{api['response_time_ms']} ms",
            api["speed_status"],
            api["http_reason"]
        )

    console.print(details)

    # Save history
    try:
        save_api(results, HISTORY_FILE)

        console.print(
            "\n[green]Monitoring history saved successfully![/green]"
        )

    except OSError:
        logging.exception("Unable to save monitoring history")

        console.print(
            "[red]Unable to save monitoring history![/red]"
        )

    console.print(
        f"\n[dim]Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/dim]"
    )


# Application entry point
def main():

    try:

        if CONTINUOUS_MONITORING:

            console.print(
                "[yellow]Continuous monitoring enabled. Press CTRL+C to stop.[/yellow]"
            )

            while True:

                run_monitoring()

                console.print(
                    f"\nNext check in {MONITOR_INTERVAL} seconds..."
                )

                time.sleep(MONITOR_INTERVAL)

        else:

            run_monitoring()

    except KeyboardInterrupt:

        console.print(
            "\n[yellow]Monitoring stopped by user.[/yellow]"
        )

    except Exception:

        logging.exception("Unexpected application error")

        console.print(
            "[red]Something went wrong. Check monitor.log[/red]"
        )


if __name__ == "__main__":
    main()
