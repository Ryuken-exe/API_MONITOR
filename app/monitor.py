import module
import time
from tabulate import tabulate
from yaspin import yaspin
try:
    
    # apis = [[input("API NAME > "), input("API LINK > ")]]

    apis = [("Github","https://github.com/"),
            ("Python","https://www.python.org/"),
            ("Broken API", "http://this-host-should-not-exist.invalid"),
            ("GOOGLE","https://www.google.com/")]

    
    results = []

    total = 0
    success_counting = 0
    failed_api = 0

    for api,links in apis:

        with yaspin(text=f"checking : {api}....", color="cyan") as spinner:
                
            result = module.check_api(api,links)
            total += 1

            if result:
                results.append(result)

                if result["status"] == "Up":
                    success_counting += 1
                    spinner.ok("✔")

                else:
                    failed_api += 1
                    spinner.fail("✘")
    
    print("\n----- Dashboard -----")
    print(f"Total API    : {total}")
    print(f"Success API  : {success_counting}")
    print(f"Failed API   : {failed_api}")

    print("\n----- API Execution Details -----")

    headers = ["NAME", "STATUS", "STATUS_CODE", "RESPONSE_TIME_MS", "REASON"]

    table_data = []

    for api in results:
        table_data.append([
            api["api_name"],
            api["status"],
            api["status_code"],
            api["response_time_ms"],
            api["reason"]
        ])

    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))

    print("----------")
except ValueError:
    print("Enter Correct Values !")
except KeyboardInterrupt:
    print("\nTry Again!!!")
except NameError:
    print("SOMETHING WENT WRONG \nPlease Check Again!!!")
finally:
    print("Thank you!!!")