import module
import schedule
import time

# apis = [[
#     input("Enter Your API NAME > ").strip(),
#     input("Enter Your API LINK > ").strip()
# ]]

apis = [
("Github", "https://github.com/"),
("Python", "https://www.python.org/"),
("Broken API", "http://this-host-should-not-exist.invalid"),
("GOOGLE", "https://www.google.com/")
]


module.run_monitoring(apis)


#repeting task
def repeat_api(apis):
    schedule.every(10).seconds.do(module.run_monitoring,apis)
    print("\n API Scheduler Started!!!!")



repeat_api(apis)


try:
    while True:
        schedule.run_pending()
        time.sleep(1)

except KeyboardInterrupt as e:
    print("API MONITORING STOPPED!!!")

