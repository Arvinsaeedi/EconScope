from pathlib import Path
import pandas as pd

INDICATORS = [
    "inflation",
    "gdp_growth",
    "gdp_per_capita",
    "gdp_per_capita_ppp"
]

def analyze_indicator(indicator_name):
    input_file = Path("data/processed") / f"{indicator_name}_clean.csv"
    output_dir = Path("data/gold")
    output_file = output_dir / f"{indicator_name}_summary.csv"

    df = pd.read_csv(input_file)

    summary = (
        df.groupby(["country", "country_code"])["value"]
        .agg(
            average="mean",
            maximum="max",
            minimum="min",
            standard_deviation="std",
            observations="count"
        )
        .reset_index()
    )

    summary = summary.round(2)

    output_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_file, index=False)

    print(f"\nAnalysis: {indicator_name}")
    print(summary.to_string(index=False))
    print(f"Saved to: {output_file}")

def run_analysis():
    for indicator in INDICATORS:
        analyze_indicator(indicator)

if __name__ == "__main__":
    run_analysis()
