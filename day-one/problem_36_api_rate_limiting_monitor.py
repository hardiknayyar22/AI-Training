api_usage = {
    "user1": [10, 20, 30, 50, 55, 58],
    "user2": [15, 70],
    "user3": [5, 10, 15, 20, 25, 30, 35]
}

rate_limit = 5
time_window = 60

monitoring_report = {}

for user_id, timestamps in api_usage.items():

    timestamps.sort()

    total_requests = len(timestamps)
    blocked = False
    first_violation_window = None

    for i in range(len(timestamps)):
        requests_in_window = 0

        for j in range(i, len(timestamps)):
            time_difference = timestamps[j] - timestamps[i]

            if time_difference <= time_window:
                requests_in_window = requests_in_window + 1
            else:
                break

        if requests_in_window > rate_limit:
            blocked = True
            first_violation_window = {
                "start": timestamps[i],
                "end": timestamps[i + rate_limit]
            }
            break

    monitoring_report[user_id] = {
        "total_requests": total_requests,
        "blocked": blocked,
        "first_violation_window": first_violation_window
    }


print("API RATE LIMITING MONITOR")
print("Maximum requests allowed:", rate_limit)
print("Time window:", time_window, "seconds")

for user_id, details in monitoring_report.items():
    print("\nUser:", user_id)
    print("Total Requests:", details["total_requests"])
    print("Blocked:", details["blocked"])
    print("First Violation Window:", details["first_violation_window"])

print("\nMONITORING SUMMARY")

for user_id, details in monitoring_report.items():
    if details["blocked"]:
        print(user_id, "has violated the rate limit.")
    else:
        print(user_id, "has not violated the rate limit.")
