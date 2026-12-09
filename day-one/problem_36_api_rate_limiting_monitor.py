api_usage = {
    "user1": [10, 20, 30, 50, 55, 58],
    "user2": [15, 70],
    "user3": [5, 10, 15, 20, 25, 30, 35]
}

rate_limit = 5
time_window = 60

monitoring_report = {}

for user_id, request_times in api_usage.items():
    valid_timestamps = []
    invalid_timestamp_found = False

    for timestamp in request_times:
        if isinstance(timestamp, (int, float)) and timestamp >= 0:
            valid_timestamps.append(timestamp)
        else:
            invalid_timestamp_found = True

    valid_timestamps.sort()
    total_requests = len(valid_timestamps)
    blocked = False
    first_violation_window = None

    first_position = 0

    while first_position < len(valid_timestamps):
        second_position = first_position
        requests_in_window = 0

        while second_position < len(valid_timestamps):
            time_difference = valid_timestamps[second_position] - valid_timestamps[first_position]

            if time_difference <= time_window:
                requests_in_window = requests_in_window + 1
                second_position = second_position + 1
            else:
                break

        if requests_in_window > rate_limit:
            blocked = True
            first_violation_window = {
                "start": valid_timestamps[first_position],
                "end": valid_timestamps[first_position + rate_limit]
            }
            break

        first_position = first_position + 1

    monitoring_report[user_id] = {
        "total_requests": total_requests,
        "blocked": blocked,
        "first_violation_window": first_violation_window,
        "invalid_timestamp_found": invalid_timestamp_found
    }


print("API RATE LIMITING MONITOR")
print("Maximum requests in 60 seconds:", rate_limit)

for user_id, user_report in monitoring_report.items():
    print("\nUser:", user_id)
    print("Total Requests:", user_report["total_requests"])
    print("Blocked:", user_report["blocked"])

    if user_report["first_violation_window"] is None:
        print("First Violation Window: None")
    else:
        print("First Violation Window:", user_report["first_violation_window"])

    if user_report["invalid_timestamp_found"]:
        print("Warning: Invalid timestamps were ignored.")

print("\nMONITORING SUMMARY")

for user_id, user_report in monitoring_report.items():
    if user_report["blocked"]:
        print(user_id, "has violated the rate limit.")
    else:
        print(user_id, "has not violated the rate limit.")
