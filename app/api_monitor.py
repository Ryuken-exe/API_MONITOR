# Required modules ko import kar rahe hain
import module
import time
from tabulate import tabulate
from yaspin import yaspin

try:

    # Yahan APIs ki list banayi gayi hai, jisme API ka naam aur URL diya hai
    # Agar chahe toh user se input() ke through bhi API name aur link le sakte hain

    # apis = [[input("API NAME > "), input("API LINK > ")]]

    apis = [("Github","https://github.com/"),
            ("Python","https://www.python.org/"),
            ("Broken API","http://this-host-should-not-exist.invalid"),
            ("GOOGLE","https://www.google.com/")]


    # API checking ke results store karne ke liye empty list
    results = []

    # Total APIs ki counting ke liye variable
    total = 0

    # Successfully working APIs count karne ke liye
    success_counting = 0

    # Failed APIs count karne ke liye
    failed_api = 0

    # Loop ke through ek-ek API ko check karenge
    for api,url in apis:

        # API check hone tak terminal mein loading spinner show hoga
        with yaspin(text=f"checking : {api}....", color="cyan") as spinner:

            # check_api function API ka status check karega
            result = module.check_api(api,url)

            # Har API check hone par total count increase hoga
            total += 1

            # API ka result results list mein store karenge
            results.append(result)

            # Agar API ka status Up hai toh success count increase hoga
            if result["status"] == "Up":
                    success_counting += 1

                    # Successful API ke liye green tick show hoga
                    spinner.ok("✔")

            else:
                # Agar API working nahi hai toh failed count increase hoga
                failed_api += 1

                # Failed API ke liye cross symbol show hoga
                spinner.fail("✘")

    # API checking ke baad dashboard display karenge
    print("\n----- Dashboard -----")

    # Total APIs kitni check hui hain
    print(f"Total API    : {total}")

    # Kitni APIs successfully working hain
    print(f"Success API  : {success_counting}")

    # Kitni APIs fail hui hain
    print(f"Failed API   : {failed_api}")

    # Har API ki detailed execution information display karenge
    print("\n----- API Execution Details -----")

    # Table ke column headings define kar rahe hain
    headers = ["NAME", "STATUS", "STATUS_CODE", "RESPONSE_TIME_MS", "REASON"]

    # Table ka data store karne ke liye empty list
    table_data = []

    # Results list se har API ki details extract karenge
    for api in results:
        table_data.append([
            api["api_name"],          # API ka naam
            api["status"],            # API ka current status (Up/Down)
            api["status_code"],       # HTTP status code
            api["response_time_ms"],  # Response aane mein laga time (milliseconds)
            api["reason"]             # API fail ya success hone ka reason
        ])

    # Tabulate library ki help se formatted table print karenge
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))

    # Final separator print karenge
    print("----------")

# Agar list ya index available nahi hai toh IndexError handle hoga
except IndexError:
    print("Sorry Index Not Available !")

# Agar dictionary mein required key nahi mili toh KeyError handle hoga
except KeyError:
    print("KEY ERROR")

# Agar kisi function ko incorrect data type mila toh TypeError handle hoga
except TypeError:
    print("SOMETHING WENT WRONG!!!")

# Agar try block successfully execute ho gaya toh else block chalega
else:
    print("Thank you!!!")