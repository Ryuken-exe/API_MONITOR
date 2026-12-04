
def calculate_analytics(results):

    total = len(results)

    if total == 0:
        return {
            "total": 0,
            "up": 0,
            "failed": 0,
            "uptime": 0,
            "average_response": 0,
            "minimum_response": 0,
            "maximum_response": 0
        }

    up = sum(
        1 for api in results
        if api["status"] == "Up"
    )

    failed = total - up

    uptime = (up / total) * 100

    # Only numeric response times
    response_times = [
        api["response_time_ms"]
        for api in results
        if isinstance(api["response_time_ms"], (int, float))
        and api["status_code"] != "N/A"
    ]

    if response_times:
        average = round(
            sum(response_times) / len(response_times), 2
        )

        minimum = min(response_times)
        maximum = max(response_times)

    else:
        average = minimum = maximum = 0

    return {
        "total": total,
        "up": up,
        "failed": failed,
        "uptime": round(uptime, 2),
        "average_response": average,
        "minimum_response": minimum,
        "maximum_response": maximum
    }
