
from pathlib import Path
import pandas as pd

INPUT_FILE = Path("data/gold/sensitivity_analysis_detailed.csv")
OUTPUT_DIR = Path("data/gold")


def analyze_weight_scenarios():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Missing file: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)

    # Keep only Saudi Arabia and Türkiye
    comparison = df[
        df["country_code"].isin(["SAU", "TUR"])
    ].copy()

    # Convert country rows into columns
    scores = comparison.pivot(
        index="scenario",
        columns="country_code",
        values="overall_score"
    ).reset_index()

    weights = comparison[
        [
            "scenario",
            "inflation_weight",
            "growth_weight",
            "income_weight"
        ]
    ].drop_duplicates("scenario")

    results = scores.merge(weights, on="scenario")

    # Calculate score difference
    results["turkiye_minus_saudi"] = (
        results["TUR"] - results["SAU"]
    ).round(2)

    results["winner"] = results.apply(
        lambda row:
            "Türkiye" if row["TUR"] > row["SAU"]
            else "Saudi Arabia" if row["SAU"] > row["TUR"]
            else "Tie",
        axis=1
    )

    # Select scenarios where Türkiye ranks first
    turkiye_wins = results[
        results["winner"] == "Türkiye"
    ].copy()

    turkiye_wins = turkiye_wins.sort_values(
        "turkiye_minus_saudi",
        ascending=False
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "weight_scenario_insights.csv"

    turkiye_wins.to_csv(output_file, index=False)

    print("\nWEIGHT SCENARIO INSIGHTS")
    print("\nTotal scenarios:", len(results))
    print("Türkiye wins:", len(turkiye_wins))
    print("Saudi Arabia wins:", (results["winner"] == "Saudi Arabia").sum())

    if not turkiye_wins.empty:

        print("\nTÜRKIYE WINNING CONDITIONS")

        print(
            turkiye_wins[
                [
                    "scenario",
                    "inflation_weight",
                    "growth_weight",
                    "income_weight",
                    "TUR",
                    "SAU",
                    "turkiye_minus_saudi"
                ]
            ].to_string(index=False)
        )

        print("\nAVERAGE WEIGHTS IN TÜRKIYE-WINNING SCENARIOS")

        for column, label in [
            ("inflation_weight", "Inflation"),
            ("growth_weight", "GDP Growth"),
            ("income_weight", "GDP per Capita PPP")
        ]:
            print(
                f"{label}: "
                f"{turkiye_wins[column].mean():.2f}%"
            )

        best_scenario = turkiye_wins.iloc[0]

        print("\nSTRONGEST TÜRKIYE SCENARIO")
        print(best_scenario.to_string())

    else:
        print("\nTürkiye did not win any scenario.")

    print(f"\nSaved to: {output_file}")


if __name__ == "__main__":
    analyze_weight_scenarios()
