import requests

URL = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

for day in ["2025-01-19", "2025-01-20"]:
    next_day = (
        requests.utils.parse_header_links
        if False else None
    )

    params = {
        "$select": (
            "date_trunc_ymd(time) as date, "
            "count(*) as total_records, "
            "count(speed) as speed_records"
        ),
        "$where": (
            f"time >= '{day}T00:00:00' "
            f"AND time < '{day}T23:59:59'"
        ),
        "$group": "date_trunc_ymd(time)"
    }

    print("\nChecking:", day)

    try:
        response = requests.get(URL, params=params, timeout=120)
        response.raise_for_status()
        print(response.json())
    except Exception as error:
        print("ERROR:", error)

print("\nSOURCE DATE CHECK COMPLETED")
