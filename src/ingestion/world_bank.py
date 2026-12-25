import json
from pathlib import Path

import requests


COUNTRIES = ["IRN", "TUR", "SAU"]

INDICATORS = {
    "inflation": "FP.CPI.TOTL.ZG",
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "gdp_per_capita": "NY.GDP.PCAP.CD",
    "gdp_per_capita_ppp": "NY.GDP.PCAP.PP.KD"
}

BASE_URL = "https://api.worldbank.org/v2"


def fetch_indicator(indicator_name, indicator_code):
    countries = ";".join(COUNTRIES)

    url = (
        f"{BASE_URL}/country/{countries}"
        f"/indicator/{indicator_code}"
    )

    params = {
        "date": "2000:2025",
        "format": "json",
        "per_page": 1000
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or len(data) < 2:
        raise ValueError(f"Unexpected API response: {indicator_name}")

    return data


def save_raw_data(data, indicator_name):
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"{indicator_name}_raw.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Saved: {output_file}")


def run_ingestion():
    for name, code in INDICATORS.items():
        print(f"Fetching {name}...")

        data = fetch_indicator(name, code)
        save_raw_data(data, name)


if __name__ == "__main__":
    run_ingestion()
