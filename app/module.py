import os
import json
import requests
import time
from urllib.parse import urlparse
from tabulate import tabulate
from yaspin import yaspin
from rich.progress import track
from rich import print


# FIRST FUNCTION
def check_api_response(url):

    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)

        end_time = time.perf_counter()
        response_time_ms = (end_time - start_time) * 1000

        if 100 <= response.status_code <= 199:
            http_reason = "Informational"
            http_category = "1xx"

        elif 200 <= response.status_code <= 299:
            http_reason = "Successful"
            http_category = "2xx"

        elif 300 <= response.status_code <= 399:
            http_reason = "Redirection"
            http_category = "3xx"

        elif 400 <= response.status_code <= 499:
            http_reason = "Client Error"
            http_category = "4xx"

        elif 500 <= response.status_code <= 599:
            http_reason = "Server Error"
            http_category = "5xx"

        else:
            http_reason = "Unknown Status"
            http_category = "Unknown"


        # API Speed Identification
        if response_time_ms <= 200:
            speed_status = "Good"
        elif response_time_ms <= 500:
            speed_status = "Normal"
        else:
            speed_status = "Very Slow"


        return {
            "status_code": response.status_code,
            "response_time_ms": f"{response_time_ms:.2f}",
            "http_category" : http_category,
            "http_reason": http_reason,
            "status": speed_status
        }

    # Handling request exceptions
    except requests.TooManyRedirects:
        http_reason = "TooManyRedirects"
        http_category = "API/Backend Error"

    except requests.exceptions.Timeout:
        http_reason = "Request Timeout"
        http_category = "Network Error"

    except requests.exceptions.InvalidURL:
        http_reason = "URL IS INVALID"
        http_category = "URL Error"

    except requests.exceptions.ConnectionError:
        http_reason = "Connection Failed"
        http_category = "Connection Error"

    except requests.exceptions.RequestException:
        http_reason = "Request Failed"
        http_category = "Request Error"

    end_time = time.perf_counter()
    response_time_ms = (end_time - start_time) * 1000

    return {
        "status_code": "N/A",
        "response_time_ms": f"{response_time_ms:.2f}",
        "http_category" : http_category,
        "http_reason": http_reason,
        "status": "Unavailable"
    }


# SECOND FUNCTION
def check_api(api_name, url):

    api_response = check_api_response(url)
    status_code = api_response["status_code"]

    # Checking whether API is Up or Down
    if status_code == "N/A":
        api_health = "Down" 
    
    elif 200 <= status_code < 300:
        api_health = "Up"

    elif 300 <= status_code < 400:
        api_health = "Redirect"

    elif 400 <=  status_code < 500:
        api_health =  "Client Error"

    elif 500 <= status_code < 600:
        api_health = "Server Error"
    else:
        api_health = "Unknown"


    result = {
        "api_name": api_name,
        "api_url": url,
        "status": api_health,
        "status_code": status_code,
        "http_category" : api_response["http_category"],
        "response_time_ms": api_response["response_time_ms"],
        "speed_status" : api_response["status"],
        "http_reason": api_response["http_reason"]
    }

    return result


# THIRD FUNCTION
def save_api(results):

    base_dir = os.path.dirname(os.path.abspath(__file__))

    file_path = os.path.join(base_dir,"output.json")

    with open("app/output.json", "w") as file:
        json.dump({"apis": results}, file, indent=4)

    print("\nAPI Data Saved Successfully")

# FOURTH FUNCTION
def check_url(url):
    valid = "Valid URL"
    not_valid = "Invalid URL"
    parsed = urlparse(url.strip())
    if parsed.scheme in ("http","https") and parsed.netloc:
        return valid
    else: 
        return not_valid

#FIVE FUNCTION
# def repeat_api(apis):
#     schedule.every().day.at("23:58").do(run_monitoring,apis)


#MAIN FUNCTIONS 
def run_monitoring(apis):
    try:
            results = []

            total = 0
            success_counting = 0
            failed_api = 0

            for api, url in apis:
              
              

                checking =  check_url(url)
                total = len(apis)

                if checking == "Valid URL":

                    with yaspin(
                            text=f"checking : {api}....",
                            color="cyan"
                        ) as spinner:

                            result = check_api(api, url)

                            results.append(result)

                            if result["status"] == "Up":
                                success_counting += 1
                                spinner.ok("✔")

                            else:
                                failed_api += 1
                                spinner.fail("✘")

                else:
                    print("!!! Enter Correct API NAME AND URL !!!")
                    failed_api += 1

            # Dashboard

            for i in track(range(100), description="Processing..."):
                time.sleep(0.05)

            print("\n----- Dashboard -----")

            print(f"[white]Total API[/white] : [white]{total}[/white]")
            print(f"[green]Success API[/green] : [green]{success_counting}[/green]")
            print(f"[red]Failed API[/red] : [red]{failed_api}[/red]")

            # API Details

            print("\n----- API Execution Details -----")

            headers = [
                "NAME",
                "STATUS",
                "STATUS_CODE",
                "RESPONSE_TIME_MS",
                "API_STATUS",
                "REASON"
            ]

            table_data = []

            for api in results:
                table_data.append([
                    api["api_name"],
                    api["status"],
                    api["status_code"],
                    api["response_time_ms"],
                    api["speed_status"],
                    api["http_reason"]
                ])

            print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))

            print("----------")

            save_api(results)
            
            
    except ValueError as e:
        print(e)

    except FileNotFoundError:
        print("!!! FILE NOT EXISTS !!!")

    else:
        print("Thank you!!!")
