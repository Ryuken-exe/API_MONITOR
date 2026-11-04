import requests
import time
#FIRST FUNCTION
def check_api(api_name,url):
    try:
        status = "Down"
        start_time = time.perf_counter()
        response = requests.get(url, timeout=8)
        end_time = time.perf_counter()
        calc_time = end_time - start_time
        checker = "Up" if 200 <= response.status_code < 300 else "Down"
        result = {
            "api_name" : api_name,
            "status" : checker,
            "status_code" : response.status_code,
            "response_time_ms" : round(calc_time * 1000,2),
            "reason" : None
        }
        print(f"|{api_name.capitalize()} | {checker} | Status code: {response.status_code} | Response Time >> {calc_time * 1000:.2f} ms")
        return result
    except requests.exceptions.RequestException as error:
        print(f"|{api_name.capitalize()} !! Request Failed !! Server is {status}")
        failed_result = {
            "api_name" : api_name,
            "status" : "Down",
            "status_code" : "N/A",
            "response_time_ms" : "N/A",
            "reason" : "Error"
}
        return failed_result