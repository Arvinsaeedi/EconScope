
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/processed")
OUTPUT_DIR = Path("data/gold")

INDICATORS = {
    "inflation": False,
    "gdp_growth": True,
    "gdp_per_capita_ppp": True
}


def normalize_scores(df, higher_is_better):
    min_value = df["average_value"].min()
    max_value = df["average_value"].max()

    if max_value == min_value:
        return pd.Series(50.0, index=df.index)

    scores = (
        (df["average_value"] - min_value)
        / (max_value - min_value)
    ) * 100

    if not higher_is_better:
        scores = 100 - scores

    return scores.round(2)


def calculate_performance_score():
    results = []

    for indicator, higher_is_better in INDICATORS.items():
        file_path = DATA_DIR / f"{indicator}_clean.csv"
        df = pd.read_csv(file_path)

        averages = (
            df.groupby(["country", "country_code"])["value"]
            .mean()
            .reset_index(name="average_value")
        )

        averages["score"] = normalize_scores(
            averages,
            higher_is_better
        )

        averages["indicator"] = indicator

        results.append(averages)

    combined = pd.concat(results, ignore_index=True)

    score_table = combined.pivot(
        index=["country", "country_code"],
        columns="indicator",
        values="score"
    ).reset_index()

    score_table.columns.name = None

    score_table["overall_score"] = (
        score_table[list(INDICATORS.keys())]
        .mean(axis=1)
        .round(2)
    )

    score_table = score_table.sort_values(
        "overall_score",
        ascending=False
    ).reset_index(drop=True)

    score_table["rank"] = score_table.index + 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "economic_performance_score.csv"

    score_table.to_csv(output_file, index=False)

    print("\nEconomic Performance Score")
    print(score_table.to_string(index=False))
    print(f"\nSaved to: {output_file}")


if __name__ == "__main__":
    calculate_performance_score()
