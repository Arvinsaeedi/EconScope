
from pathlib import Path
from itertools import product

import pandas as pd

DATA_DIR = Path("data/processed")
OUTPUT_DIR = Path("data/gold")

INDICATORS = {
    "inflation": False,
    "gdp_growth": True,
    "gdp_per_capita_ppp": True
}

WEIGHT_STEP = 10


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


def calculate_indicator_scores():
    results = []

    for indicator, higher_is_better in INDICATORS.items():
        file_path = DATA_DIR / f"{indicator}_clean.csv"

        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")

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

    return score_table


def generate_weight_scenarios():
    values = range(0, 101, WEIGHT_STEP)

    scenarios = []

    for weights in product(values, repeat=len(INDICATORS)):
        if sum(weights) == 100:
            scenarios.append(
                dict(zip(INDICATORS.keys(), weights))
            )

    return scenarios


def run_sensitivity_analysis():
    score_table = calculate_indicator_scores()
    scenarios = generate_weight_scenarios()

    results = []

    for scenario_number, weights in enumerate(scenarios, start=1):

        scenario_result = score_table[
            ["country", "country_code"]
        ].copy()

        scenario_result["scenario"] = scenario_number

        scenario_result["inflation_weight"] = weights["inflation"]
        scenario_result["growth_weight"] = weights["gdp_growth"]
        scenario_result["income_weight"] = weights["gdp_per_capita_ppp"]

        scenario_result["overall_score"] = sum(
            score_table[indicator] * (weight / 100)
            for indicator, weight in weights.items()
        ).round(2)

        scenario_result = scenario_result.sort_values(
            "overall_score",
            ascending=False
        ).reset_index(drop=True)

        scenario_result["rank"] = scenario_result.index + 1

        results.append(scenario_result)

    final_result = pd.concat(results, ignore_index=True)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    detailed_file = OUTPUT_DIR / "sensitivity_analysis_detailed.csv"

    final_result.to_csv(detailed_file, index=False)

    # Calculate ranking stability
    ranking_summary = (
        final_result.groupby(["country", "country_code"])
        .agg(
            first_place=("rank", lambda x: (x == 1).sum()),
            second_place=("rank", lambda x: (x == 2).sum()),
            third_place=("rank", lambda x: (x == 3).sum()),
            average_rank=("rank", "mean"),
            min_score=("overall_score", "min"),
            max_score=("overall_score", "max"),
            average_score=("overall_score", "mean")
        )
        .reset_index()
    )

    ranking_summary["first_place_pct"] = (
        ranking_summary["first_place"] / len(scenarios) * 100
    ).round(2)

    ranking_summary["second_place_pct"] = (
        ranking_summary["second_place"] / len(scenarios) * 100
    ).round(2)

    ranking_summary["third_place_pct"] = (
        ranking_summary["third_place"] / len(scenarios) * 100
    ).round(2)

    ranking_summary["average_rank"] = (
        ranking_summary["average_rank"].round(2)
    )

    ranking_summary["average_score"] = (
        ranking_summary["average_score"].round(2)
    )

    summary_file = OUTPUT_DIR / "sensitivity_analysis_summary.csv"

    ranking_summary.to_csv(summary_file, index=False)

    print("\nSENSITIVITY ANALYSIS - ALL WEIGHT COMBINATIONS")
    print(f"\nTotal scenarios: {len(scenarios)}")

    print("\nRANKING STABILITY SUMMARY")
    print(ranking_summary.to_string(index=False))

    print(f"\nDetailed results saved to: {detailed_file}")
    print(f"Summary saved to: {summary_file}")


if __name__ == "__main__":
    run_sensitivity_analysis()
