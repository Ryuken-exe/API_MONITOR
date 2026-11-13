from urllib.parse import urlparse
import time
import json
import module
from tabulate import tabulate
from yaspin import yaspin
from rich.progress import track
from rich import print

try:
    while True:
        apis = [[
            input("Enter Your API NAME > ").strip(),
            input("Enter Your API LINK > ").strip()
        ]]
        
        # apis = [
        #     ("Github", "https://github.com/"),
        #     ("Python", "https://www.python.org/"),
        #     ("Broken API", "http://this-host-should-not-exist.invalid"),
        #     ("GOOGLE", "https://www.google.com/")
        # ]

        results = []

        total = 0
        success_counting = 0
        failed_api = 0

        for api, url in apis:

            checking =  module.check_url(url)

            if checking == "Valid URL":

                with yaspin(
                        text=f"checking : {api}....",
                        color="cyan"
                    ) as spinner:

                        result = module.check_api(api, url)

                        total += 1
                        results.append(result)

                        if result["status"] == "Up":
                            success_counting += 1
                            spinner.ok("✔")

                        else:
                            failed_api += 1
                            spinner.fail("✘")

            else:
                print("!!! Enter Correct API NAME AND URL !!!")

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

        module.save_api(results)
        
        print("\n 1 = Repeat Or 2 = Close")
            

        while True:

         try:
            
            ask = int(input("\n > ").strip())

            if ask == 1:
                print("Repeating")
                break
            elif ask == 2:
                exit()
            else:
                raise ValueError("!!! Choose Between 1 or 2 Only !!!")
         except ValueError as e:
             print(e)


except FileNotFoundError:
    print("!!! FILE NOT EXISTS !!!")

else:
    print("Thank you!!!")
