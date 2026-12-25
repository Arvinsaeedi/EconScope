
from pathlib import Path

import pandas as pd
import plotly.express as px

INPUT_FILE = Path("data/gold/sensitivity_analysis_detailed.csv")
OUTPUT_DIR = Path("data/gold")


def create_weight_sensitivity_chart():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Missing file: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)

    # Keep Saudi Arabia and Türkiye
    df = df[df["country_code"].isin(["SAU", "TUR"])]

    # Pivot scores
    scores = df.pivot(
        index="scenario",
        columns="country_code",
        values="overall_score"
    ).reset_index()

    weights = df[
        ["scenario", "growth_weight"]
    ].drop_duplicates("scenario")

    comparison = scores.merge(weights, on="scenario")

    comparison["score_difference"] = (
        comparison["TUR"] - comparison["SAU"]
    ).round(2)

    # Average difference for each growth weight
    trend = (
        comparison.groupby("growth_weight")["score_difference"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        trend,
        x="growth_weight",
        y="score_difference",
        markers=True,
        title="Impact of GDP Growth Weight on Economic Performance",
        labels={
            "growth_weight": "GDP Growth Weight (%)",
            "score_difference": "Türkiye Score - Saudi Arabia Score"
        },
        template="plotly_white"
    )

    # Zero line indicates equal scores
    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray",
        annotation_text="Equal Performance Score"
    )

    fig.update_layout(
        title_x=0.5,
        xaxis=dict(
            dtick=10,
            ticksuffix="%"
        ),
        yaxis_title="Score Difference",
        hovermode="x unified"
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "weight_sensitivity_chart.html"

    fig.write_html(output_file)

    print("\nWEIGHT SENSITIVITY CHART")
    print(trend.to_string(index=False))
    print(f"\nChart saved to: {output_file}")


if __name__ == "__main__":
    create_weight_sensitivity_chart()
