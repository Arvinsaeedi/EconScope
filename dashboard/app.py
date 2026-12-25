
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data" / "processed"
GOLD_DIR = ROOT_DIR / "data" / "gold"

COUNTRIES = {
    "IRN": "Iran",
    "TUR": "Turkey",
    "SAU": "Saudi Arabia"
}


INDICATORS = {
    "Inflation Rate": {
        "file": "inflation_clean.csv",
        "summary": "inflation_summary.csv",
        "decade": "inflation_decade_comparison.csv",
        "yearly": "inflation_yearly_changes.csv",
        "ranking": "inflation_country_ranking.csv",
        "unit": "%",
        "description": "Annual consumer price inflation"
    },
    "GDP Growth": {
        "file": "gdp_growth_clean.csv",
        "summary": "gdp_growth_summary.csv",
        "decade": "gdp_growth_decade_comparison.csv",
        "yearly": "gdp_growth_yearly_changes.csv",
        "ranking": "gdp_growth_country_ranking.csv",
        "unit": "%",
        "description": "Annual GDP growth rate"
    },
    "GDP per Capita": {
        "file": "gdp_per_capita_clean.csv",
        "summary": "gdp_per_capita_summary.csv",
        "decade": "gdp_per_capita_decade_comparison.csv",
        "yearly": "gdp_per_capita_yearly_changes.csv",
        "ranking": "gdp_per_capita_country_ranking.csv",
        "unit": "US$",
        "description": "GDP per capita in current US dollars"
    },
    "GDP per Capita (PPP)": {
        "file": "gdp_per_capita_ppp_clean.csv",
        "summary": "gdp_per_capita_ppp_summary.csv",
        "decade": "gdp_per_capita_ppp_decade_comparison.csv",
        "yearly": "gdp_per_capita_ppp_yearly_changes.csv",
        "ranking": "gdp_per_capita_ppp_country_ranking.csv",
        "unit": "Int'l $",
        "description": "GDP per capita, PPP (constant 2021 international dollars)"
    }
}



st.set_page_config(
    page_title="EconScope",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EconScope")
st.subheader("Economic Intelligence Dashboard")

st.markdown(
    "Explore economic performance and compare Iran, Turkey, and Saudi Arabia."
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_indicator = st.sidebar.selectbox(
    "Economic Indicator",
    options=list(INDICATORS.keys())
)

config = INDICATORS[selected_indicator]

data_file = DATA_DIR / config["file"]
summary_file = GOLD_DIR / config["summary"]
decade_file = GOLD_DIR / config["decade"]
yearly_file = GOLD_DIR / config["yearly"]
ranking_file = GOLD_DIR / config["ranking"]

if not data_file.exists():
    st.error("Data file not found. Run the data pipeline first.")
    st.stop()

df = pd.read_csv(data_file)
df["country_name"] = df["country_code"].map(COUNTRIES)

available_countries = sorted(
    df["country_name"].dropna().unique()
)

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    options=available_countries,
    default=available_countries
)

min_year = int(df["year"].min())
max_year = int(df["year"].max())

year_range = st.sidebar.slider(
    "Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

filtered_df = df[
    (df["country_name"].isin(selected_countries))
    & (df["year"].between(year_range[0], year_range[1]))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()



def format_value(value):
    if config["unit"] == "%":
        return f"{value:.2f}%"
    return f"{config['unit']} {value:,.2f}"


st.caption(config["description"])

# Dashboard tabs
overview_tab, trends_tab, decade_tab, yearly_tab, ranking_tab, score_tab = st.tabs(
    [
        "Overview",
        "Historical Trends",
        "Decade Comparison",
        "Yearly Changes",
        "Country Ranking",
        "Performance Score"
    ]
)


# Overview
with overview_tab:
    st.header(f"{selected_indicator} Overview")

    latest_data = (
        filtered_df.sort_values("year")
        .groupby("country_code")
        .tail(1)
    )

    columns = st.columns(max(len(latest_data), 1))

    for column, (_, row) in zip(columns, latest_data.iterrows()):
        column.metric(
            label=f"{row['country_name']} - Latest Value",
            value=format_value(row["value"]),
            help=f"Latest available year: {int(row['year'])}"
)
    st.divider()

    st.subheader("Statistical Summary")

    if summary_file.exists():
        summary = pd.read_csv(summary_file)

        summary = summary[
            summary["country_code"].isin(
                filtered_df["country_code"].unique()
            )
        ]

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    st.subheader("Historical Data")

    st.dataframe(
        filtered_df.sort_values(

            ["country_name", "year"],
            ascending=[True, False]
        ),
        use_container_width=True,
        hide_index=True
    )


# Historical Trends
with trends_tab:
    st.header("Historical Economic Trends")

    fig = px.line(
        filtered_df,
        x="year",
        y="value",
        color="country_name",
        markers=True,
        title=f"{selected_indicator} by Country",
        labels={
            "year": "Year",
            "value": f"Value ({config['unit']})",
            "country_name": "Country"
        }
    )

    fig.update_layout(
        hovermode="x unified",
        legend_title="Country"
    )

    st.plotly_chart(fig, use_container_width=True)


# Decade Comparison
with decade_tab:
    st.header("Economic Performance by Decade")

    if decade_file.exists():
        decade_df = pd.read_csv(decade_file)

        decade_df = decade_df[
            decade_df["country_code"].isin(
                filtered_df["country_code"].unique()
            )
        ]

        decade_df = decade_df[
            decade_df["decade"].between(
                (year_range[0] // 10) * 10,
                (year_range[1] // 10) * 10
            )
        ]

        fig = px.bar(
            decade_df,
            x="decade",
            y="value",
            color="country",
            barmode="group",
            title=f"Average {selected_indicator} by Decade",
            labels={

                "decade": "Decade",
                "value": f"Average ({config['unit']})",
                "country": "Country"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(

            decade_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Decade analysis file not found. Run the pipeline.")


# Yearly Changes
with yearly_tab:
    st.header("Year-over-Year Changes")

    if yearly_file.exists():
        yearly_df = pd.read_csv(yearly_file)

        yearly_df = yearly_df[
            (yearly_df["country_code"].isin(
                filtered_df["country_code"].unique()
            ))
            & yearly_df["year"].between(
                year_range[0], year_range[1]
            )
        ]

        fig = px.line(
            yearly_df,
            x="year",
            y="yearly_change",
            color="country",
            markers=True,
            title="Percentage Change in Indicator Value",
            labels={
                "year": "Year",
                "yearly_change": "Change (%)",
                "country": "Country"
            }
        )

        fig.add_hline(y=0, line_dash="dash")

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "This chart shows percentage changes in the indicator's "
            "value, not percentage-point changes."
        )

        st.dataframe(
            yearly_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Yearly analysis file not found. Run the pipeline.")


# Country Ranking
with ranking_tab:
    st.header("Country Ranking")

    if ranking_file.exists():
        ranking_df = pd.read_csv(ranking_file)

        ranking_df = ranking_df[
            ranking_df["country_code"].isin(
                filtered_df["country_code"].unique()
            )
        ]

        fig = px.bar(
            ranking_df,
            x="country",
            y="average_value",
            color="country",
            text="average_value",
            title="Average Indicator Value by Country",
            labels={
                "country": "Country",
                "average_value": f"Average ({config['unit']})"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            ranking_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Ranking is based on average indicator values in descending order. "
            "A higher rank does not necessarily mean better economic performance."
        )
    else:
        st.warning("Ranking file not found. Run the pipeline.")


# Economic Performance Score
with score_tab:
    st.header("Economic Performance Score")

    score_file = GOLD_DIR / "economic_performance_score.csv"

    if score_file.exists():
        score_df = pd.read_csv(score_file)

        selected_score_df = score_df[
            score_df["country_code"].isin(
                filtered_df["country_code"].unique()
            )
        ]

        if selected_score_df.empty:
            st.warning("No performance scores available.")
        else:
            st.subheader("Overall Economic Performance")

            fig = px.bar(
                selected_score_df.sort_values(
                    "overall_score",
                    ascending=True
                ),
                x="overall_score",
                y="country",
                orientation="h",
                text="overall_score",
                title="Overall Economic Performance Score",
                labels={
                    "overall_score": "Score (0-100)",
                    "country": "Country"
                }
            )

            fig.update_layout(
                xaxis_range=[0, 100],
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("Indicator Scores")

            score_columns = [
                "inflation",
                "gdp_growth",
                "gdp_per_capita_ppp"
            ]

            score_melted = selected_score_df.melt(
                id_vars=["country"],
                value_vars=score_columns,
                var_name="indicator",
                value_name="score"
            )

            fig = px.bar(
                score_melted,
                x="country",
                y="score",
                color="indicator",
                barmode="group",
                text="score",
                title="Performance by Economic Indicator",
                labels={
                    "country": "Country",
                    "score": "Score (0-100)",
                    "indicator": "Indicator"
                }
            )

            fig.update_layout(
                yaxis_range=[0, 100]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                selected_score_df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Experimental composite index based on equal-weighted "
                "Min-Max normalized indicators. It is not an official "
                "measure of economic welfare or development."
            )
    else:
        st.warning(
            "Performance score not found. Run the data pipeline first."
        )

st.divider()

st.caption("Data Source: World Bank Open Data API")
st.caption("Developed by Arvin Saeedi | EconScope")

