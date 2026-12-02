import requests

url = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

params = {
    "$select": (
        "date_trunc_ymd(time) as date, "
        "segment_id, street, direction, from_street, to_street, "
        "avg(length) as segment_length_miles, "
        "avg(speed) as avg_speed_mph, "
        "avg(bus_count) as avg_bus_count, "
        "avg(message_count) as avg_message_count, "
        "count(*) as observation_count"
    ),
    "$where": (
        "time >= '2024-06-11T00:00:00' "
        "AND time < '2024-06-12T00:00:00' "
        "AND speed >= 0"
    ),
    "$group": (
        "date_trunc_ymd(time), segment_id, street, "
        "direction, from_street, to_street"
    ),
    "$order": "date, segment_id",
    "$limit": 5
}

try:
    response = requests.get(url, params=params, timeout=120)
    print("STATUS:", response.status_code)
    print(response.text[:5000])
except requests.exceptions.RequestException as error:
    print("API ERROR:", error)
