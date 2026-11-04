import module
total = 0
success_counting = 0
failed_api = 0
try:
    apis = [[input("API NAME > "), input("API LINK > ")]]

    # dummy apis = [("Github","https://github.com/"),
    #         ("Python","https://www.python.org/"),
    #         ("Broken API", "http://this-host-should-not-exist.invalid"),
    #         ("GOOGLE","https://www.google.com/")]


    results = []

    for api,links in apis:
        result = module.check_api(api,links)
        total += 1

        if result:
            results.append(result)
            if result["status"] == "Up":
                success_counting += 1
            else:
                failed_api += 1


    print("\n----- Dashboard -----")
    print(f"Total Api : {total}")
    print(f"Success API : {success_counting}")
    print(f"Failed API : {failed_api}")

    print("\n----------")

    print("| NAME \t | STATUS \t| STATUS_CODE \t| RESPONSE_TIME_MS \t| Reason |")

    for num,api in enumerate(results):
        print(
        api["api_name"].ljust(20),
        api["status"].ljust(15),
        str(api["status_code"]).ljust(15),
        str(api["response_time_ms"]).ljust(15),
        str(api["reason"]).ljust(15)
    )

    print("----------")
except ValueError:
    print("Enter Correct Values !")
except KeyboardInterrupt:
    print("\nTry Again!!!")
finally:
    print("Thank you!!!")