import requests
import time

# FIRST FUNCTION
def calc_api(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)
        end_time = time.perf_counter()

        calc_time = (end_time - start_time) * 1000

        if 100 <= response.status_code and response.status_code <= 199:
            reason = "Informational"

        elif 200 <= response.status_code and response.status_code <= 299:
            reason = "Successful"
        
        elif 300 <= response.status_code and response.status_code <= 399:
            reason = "Redirection"

        elif 400 <= response.status_code and response.status_code <= 499:
            reason = "Client Error"

        else:
            reason = "Server Error"

        return {
            "status_code": response.status_code,
            "response_time_ms": f"{calc_time:.2f}",
            "reason": reason
        }

    
    #Exception Part 
    except requests.exceptions.Timeout:
        reason = "Request Timeout"

    except requests.exceptions.InvalidURL:
        reason = "URL IS INAVLID"

    except requests.exceptions.ConnectionError:
        reason = "Connection Failed"

    except requests.exceptions.RequestException:
        reason = "Request Failed"


    end_time = time.perf_counter()
    calc_time = (end_time - start_time) * 1000

    return {
            "status_code": "N/A",
            "response_time_ms": f"{calc_time:.2f}",
            "reason": reason
        }


# SECOND FUNCTION
def check_api(api_name, url):

    
    api_result = calc_api(url)

    status_code = api_result["status_code"]

    if status_code != "N/A" and 200 <= status_code < 300:
        checker = "Up"
    else:
        checker = "Down"

    result = {
        "api_name": api_name,
        "status": checker,
        "status_code": status_code,
        "response_time_ms": api_result["response_time_ms"],
        "reason": api_result["reason"]
    }

    return result
