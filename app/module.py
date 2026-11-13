import json
import requests
import time
from urllib.parse import urlparse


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
        "Http http_category" : api_response["http_category"],
        "response_time_ms": api_response["response_time_ms"],
        "speed_status" : api_response["status"],
        "http_reason": api_response["http_reason"]
    }

    return result


# THIRD FUNCTION
def save_api(results):

    with open("app/output.json", "w") as file:
        json.dump({"apis": results}, file, indent=4)

    print("\nAPI Data Saved Successfully")

# FOURTH FUNCTION
def check_url(url):
    valid = "Valid URL"
    not_valid = "Invalid URL"
    parsed = urlparse(url)
    if parsed.scheme in ("http","https") and parsed.netloc:
        return valid
    else: 
        return not_valid

#FIVE FUNCTION
"""SCHEDULE """
