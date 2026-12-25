
from pathlib import Path
import pandas as pd

INDICATORS = [
    "inflation",
    "gdp_growth",
    "gdp_per_capita",
    "gdp_per_capita_ppp"
]

DATA_DIR = Path("data/processed")
OUTPUT_DIR = Path("data/gold")


def analyze_decades(indicator):
    file_path = DATA_DIR / f"{indicator}_clean.csv"
    df = pd.read_csv(file_path)

    df["decade"] = (df["year"] // 10) * 10

    result = (
        df.groupby(["country", "country_code", "decade"])["value"]
        .mean()
        .reset_index()
    )

    result["value"] = result["value"].round(2)

    output_file = OUTPUT_DIR / f"{indicator}_decade_comparison.csv"
    result.to_csv(output_file, index=False)

    print(f"Decade analysis saved: {output_file}")


def analyze_yearly_changes(indicator):
    file_path = DATA_DIR / f"{indicator}_clean.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values(["country_code", "year"])

    df["yearly_change"] = (
        df.groupby("country_code")["value"].pct_change() * 100
    )

    df["yearly_change"] = df["yearly_change"].round(2)

    output_file = OUTPUT_DIR / f"{indicator}_yearly_changes.csv"
    df.to_csv(output_file, index=False)

    print(f"Yearly change analysis saved: {output_file}")


def analyze_country_ranking(indicator):
    file_path = DATA_DIR / f"{indicator}_clean.csv"
    df = pd.read_csv(file_path)

    ranking = (
        df.groupby(["country", "country_code"])["value"]
        .mean()
        .reset_index(name="average_value")
    )

    # Lower inflation is better.
    # Higher values are better for the other indicators.
    ascending = indicator == "inflation"

    ranking = ranking.sort_values(
        "average_value",
        ascending=ascending
    ).reset_index(drop=True)

    ranking["rank"] = ranking.index + 1
    ranking["average_value"] = ranking["average_value"].round(2)

    output_file = OUTPUT_DIR / f"{indicator}_country_ranking.csv"
    ranking.to_csv(output_file, index=False)

    print(f"\nCountry ranking: {indicator}")
    print(ranking.to_string(index=False))
    print(f"Saved to: {output_file}")


def run_trend_analysis():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for indicator in INDICATORS:
        print(f"\nAnalyzing trends: {indicator}")

        analyze_decades(indicator)
        analyze_yearly_changes(indicator)
        analyze_country_ranking(indicator)


if __name__ == "__main__":
    run_trend_analysis()
