import json
from pathlib import Path

import requests


COUNTRIES = ["IRN", "TUR", "SAU"]
INDICATOR = "FP.CPI.TOTL.ZG"

BASE_URL = "https://api.worldbank.org/v2"


def fetch_inflation():
    countries = ";".join(COUNTRIES)
    url = f"{BASE_URL}/country/{countries}/indicator/{INDICATOR}"

    params = {
        "date": "2000:2025",
        "format": "json",
        "per_page": 1000
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()


def save_raw_data(data):
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "inflation_raw.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Data saved to {output_file}")


if __name__ == "__main__":
    data = fetch_inflation()
    save_raw_data(data)
