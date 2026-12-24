from pathlib import Path

import pandas as pd


def analyze_inflation():
    input_file = Path("data/processed/inflation_clean.csv")
    output_dir = Path("data/gold")
    output_file = output_dir / "inflation_summary.csv"

    df = pd.read_csv(input_file)

    summary = (
        df.groupby(["country", "country_code"])["inflation"]
        .agg(
            average_inflation="mean",
            maximum_inflation="max",
            minimum_inflation="min",
            standard_deviation="std",
            observations="count"
        )
        .reset_index()
    )

    summary = summary.round(2)

    output_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_file, index=False)

    print("\nInflation Analysis:")
    print(summary.to_string(index=False))
    print(f"\nSummary saved to {output_file}")


if __name__ == "__main__":
    analyze_inflation()
