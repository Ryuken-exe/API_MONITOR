import json
import requests
import time


# FIRST FUNCTION
def calc_api(url):

    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)

        end_time = time.perf_counter()
        calc_time = (end_time - start_time) * 1000

        # Checking HTTP status code
        if 100 <= response.status_code <= 199:
            reason = "Informational"
        elif 200 <= response.status_code <= 299:
            reason = "Successful"
        elif 300 <= response.status_code <= 399:
            reason = "Redirection"
        elif 400 <= response.status_code <= 499:
            reason = "Client Error"
        else:
            reason = "Server Error"

        # API Speed Identification
        if calc_time <= 200:
            identify_api = "Good"
        elif calc_time <= 500:
            identify_api = "Normal"
        else:
            identify_api = "Very Slow"

        return {
            "status_code": response.status_code,
            "response_time_ms": f"{calc_time:.2f}",
            "reason": reason,
            "status": identify_api
        }

    # Handling request exceptions
    except requests.exceptions.Timeout:
        reason = "Request Timeout"

    except requests.exceptions.InvalidURL:
        reason = "URL IS INVALID"

    except requests.exceptions.ConnectionError:
        reason = "Connection Failed"

    except requests.exceptions.RequestException:
        reason = "Request Failed"

    end_time = time.perf_counter()
    calc_time = (end_time - start_time) * 1000

    return {
        "status_code": "N/A",
        "response_time_ms": f"{calc_time:.2f}",
        "reason": reason,
        "status": "Unavailable"
    }


# SECOND FUNCTION
def check_api(api_name, url):

    api_result = calc_api(url)
    status_code = api_result["status_code"]

    # Checking whether API is Up or Down
    if status_code != "N/A" and 200 <= status_code < 300:
        checker = "Up"
    else:
        checker = "Down"

    result = {
        "api_name": api_name,
        "api_url": url,
        "status": checker,
        "status_code": status_code,
        "response_time_ms": api_result["response_time_ms"],
        "Api_Status": api_result["status"],
        "reason": api_result["reason"]
    }

    return result


# THIRD FUNCTION
def save_api(results):

    with open("app/output.json", "w") as file:
        json.dump({"apis": results}, file, indent=4)

    print("\nAPI Data Saved Successfully")
