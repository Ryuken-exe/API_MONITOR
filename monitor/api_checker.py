
import requests
import time

from monitor.url_validator import check_url


def check_api_response(url, timeout=5):

    start_time = time.perf_counter()

    try:
        if not check_url(url):
            raise ValueError("Invalid URL")

        response = requests.get(
            url,
            timeout=timeout,
            allow_redirects=True
        )

        response_time = (
            time.perf_counter() - start_time
        ) * 1000

        status_code = response.status_code
        response.close()

        # HTTP classification
        if 200 <= status_code < 300:
            category = "2xx"
            reason = "Successful"

        elif 300 <= status_code < 400:
            category = "3xx"
            reason = "Redirection"

        elif 400 <= status_code < 500:
            category = "4xx"
            reason = "Client Error"

        elif 500 <= status_code < 600:
            category = "5xx"
            reason = "Server Error"

        else:
            category = "Unknown"
            reason = "Unknown Status"

        # Response speed
        if response_time <= 200:
            speed = "Good"

        elif response_time <= 500:
            speed = "Normal"

        else:
            speed = "Very Slow"

        # API health
        if 200 <= status_code < 300:
            health = "Up"

        elif 300 <= status_code < 400:
            health = "Redirect"

        elif 400 <= status_code < 500:
            health = "Client Error"

        elif 500 <= status_code < 600:
            health = "Server Error"

        else:
            health = "Unknown"

        return {
            "status_code": status_code,
            "response_time_ms": round(response_time, 2),
            "http_category": category,
            "http_reason": reason,
            "speed_status": speed,
            "status": health
        }

    except ValueError:
        reason = "Invalid URL"
        category = "URL Error"

    except requests.exceptions.Timeout:
        reason = "Request Timeout"
        category = "Network Error"

    except requests.exceptions.TooManyRedirects:
        reason = "Too Many Redirects"
        category = "Redirect Error"

    except requests.exceptions.ConnectionError:
        reason = "Connection Failed"
        category = "Connection Error"

    except requests.exceptions.RequestException:
        reason = "Request Failed"
        category = "Request Error"

    response_time = (
        time.perf_counter() - start_time
    ) * 1000

    return {
        "status_code": "N/A",
        "response_time_ms": round(response_time, 2),
        "http_category": category,
        "http_reason": reason,
        "speed_status": "Unavailable",
        "status": "Down"
    }


def check_api(api_name, url, timeout=5):

    response = check_api_response(url, timeout)

    return {
        "api_name": api_name,
        "api_url": url,
        **response
    }
