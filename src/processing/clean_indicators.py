import json
from pathlib import Path
import pandas as pd

INDICATORS = [
    "inflation",
    "gdp_growth",
    "gdp_per_capita",
    "gdp_per_capita_ppp"
]

def clean_indicator(indicator_name):
    input_file = Path("data/raw") / f"{indicator_name}_raw.json"
    output_dir = Path("data/processed")
    output_file = output_dir / f"{indicator_name}_clean.csv"

    with input_file.open("r", encoding="utf-8") as file:
        raw_data = json.load(file)

    records = raw_data[1]
    rows = []

    for record in records:
        rows.append({
            "country": record["country"]["value"],
            "country_code": record["countryiso3code"],
            "year": int(record["date"]),
            "value": record["value"]
        })

    df = pd.DataFrame(rows)

    missing = df["value"].isna().sum()
    df = df.dropna(subset=["value"])

    df = df.sort_values(
        by=["country_code", "year"]
    ).reset_index(drop=True)

    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False, encoding="utf-8")

    print(f"\nIndicator: {indicator_name}")
    print(f"Missing values: {missing}")
    print(f"Clean records: {len(df)}")
    print(f"Saved to: {output_file}")

def run_cleaning():
    for indicator in INDICATORS:
        clean_indicator(indicator)

if __name__ == "__main__":
    run_cleaning()
