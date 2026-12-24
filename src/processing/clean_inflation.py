import json
from pathlib import Path

import pandas as pd


def clean_inflation_data():
    input_file = Path("data/raw/inflation_raw.json")
    output_dir = Path("data/processed")
    output_file = output_dir / "inflation_clean.csv"

    with input_file.open("r", encoding="utf-8") as file:
        raw_data = json.load(file)

    records = raw_data[1]

    rows = []

    for record in records:
        rows.append({
            "country": record["country"]["value"],
            "country_code": record["countryiso3code"],
            "year": int(record["date"]),
            "inflation": record["value"]
        })

    df = pd.DataFrame(rows)

    missing_values = df["inflation"].isna().sum()
    print(f"Missing inflation values: {missing_values}")

    df = df.dropna(subset=["inflation"])

    df = df.sort_values(
        by=["country_code", "year"]
    ).reset_index(drop=True)

    output_dir.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_file, index=False, encoding="utf-8")

    print(df.head(10))
    print(f"Total clean records: {len(df)}")
    print(f"Data saved to {output_file}")


if __name__ == "__main__":
    clean_inflation_data()
