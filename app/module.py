import json
import requests
import time

# FIRST FUNCTION
# Ye function API ko request bhejta hai aur uska response check karta hai
def calc_api(url):
    # Request start hone ka time record kar rahe hain
    start_time = time.perf_counter()

    try:
        # API ko GET request bhej rahe hain, maximum 5 seconds ka timeout hai
        response = requests.get(url, timeout=5)

        # Response milne ke baad ka time record kar rahe hain
        end_time = time.perf_counter()

        # Total response time milliseconds mein calculate kar rahe hain
        calc_time = (end_time - start_time) * 1000

        # Agar status code 100-199 ke beech hai toh Informational
        if 100 <= response.status_code and response.status_code <= 199:
            reason = "Informational"

        # Agar status code 200-299 ke beech hai toh request successful hai
        elif 200 <= response.status_code and response.status_code <= 299:
            reason = "Successful"
        
        # Agar status code 300-399 ke beech hai toh Redirection hai
        elif 300 <= response.status_code and response.status_code <= 399:
            reason = "Redirection"

        # Agar status code 400-499 ke beech hai toh Client Error hai
        elif 400 <= response.status_code and response.status_code <= 499:
            reason = "Client Error"

        # Baaki status codes ko Server Error consider karenge
        else:
            reason = "Server Error"

        # API ka status code, response time aur reason dictionary mein return kar rahe hain
        return {
            "status_code": response.status_code,
            "response_time_ms": f"{calc_time:.2f}",
            "reason": reason
        }

    
    #Exception Part 
    # Agar request ko complete hone mein 5 seconds se zyada time lagta hai
    except requests.exceptions.Timeout:
        reason = "Request Timeout"

    # Agar diya gaya URL valid nahi hai
    except requests.exceptions.InvalidURL:
        reason = "URL IS INAVLID"

    # Agar server se connection establish nahi ho pata
    except requests.exceptions.ConnectionError:
        reason = "Connection Failed"

    # Agar koi aur requests-related error aata hai
    except requests.exceptions.RequestException:
        reason = "Request Failed"


    # Exception aane ke baad bhi total response time calculate kar rahe hain
    end_time = time.perf_counter()
    calc_time = (end_time - start_time) * 1000

    # Error ke case mein N/A status code ke saath result return kar rahe hain
    return {
            "status_code": "N/A",
            "response_time_ms": f"{calc_time:.2f}",
            "reason": reason
        }


# SECOND FUNCTION
# Ye function API ka final status check karke result prepare karta hai
def check_api(api_name, url):

    # Pehle calc_api function call karke API ka result le rahe hain
    api_result = calc_api(url)

    # API ka status code extract kar rahe hain
    status_code = api_result["status_code"]

    # Agar status code 200-299 ke beech hai toh API Up hai
    if status_code != "N/A" and 200 <= status_code < 300:
        checker = "Up"

    # Agar condition satisfy nahi hoti toh API Down hai
    else:
        checker = "Down"

    # API ki saari details ek dictionary mein store kar rahe hain
    result = {
        "api_name": api_name,
        "api_url" : url,
        "status": checker,
        "status_code": status_code,
        "response_time_ms": api_result["response_time_ms"],
        "reason": api_result["reason"]
    }

    # Final API result return kar rahe hain
    return result

# Third Function
def save_api(results):

    with open("app/output.json","a") as file:
     json.dump({"apis": results}, file, indent=4)
    if file != "":
        print("\nAPI Data Saved Successfully")
    else:
        print("Unsuccesfull")
    
def fetch_api():
    pass