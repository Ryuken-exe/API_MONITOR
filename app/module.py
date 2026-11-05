import requests
import time
#FIRST FUNCTION
def check_api(api_name,url):
    try:
        status = "Down"
        global start_time
        global end_time
        global calc_time
        start_time = time.perf_counter()
        response = requests.get(url, timeout=8)
        end_time = time.perf_counter()
        calc_time = end_time - start_time
        checker = "Up" if 200 <= response.status_code < 300 else "Down"
        result = {
            "api_name" : api_name,
            "status" : checker,
            "status_code" : response.status_code,
            "response_time_ms" : f"{calc_time * 1000:.2f}",
            "reason" : "OK"}
        
        return result
    except requests.exceptions.RequestException as error:
        failed_result = {
            "api_name" : api_name,
            "status" : "Down",
            "status_code" : "N/A",
            "response_time_ms" : f"{ calc_time * 1000:.2f}",
            "reason" : "N/A"
}
        return failed_result