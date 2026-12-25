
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
# Custom Dashboard Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F4F7FB;
}

/* Main Content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Main Title */
h1 {
    color: #163A5F !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #1F4E79 !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p {
    color: #526579;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #163A5F;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] label {
    font-weight: 600;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E3EAF2;
    padding: 22px 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(22, 58, 95, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #163A5F !important;
    font-weight: 800;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-weight: 600;
    color: #526579;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #1F6AA5;
    border-bottom-color: #1F6AA5;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #E3EAF2;
    border-radius: 12px;
    overflow: hidden;
}

/* Charts */
div[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #E3EAF2;
    border-radius: 14px;
    padding: 12px;
}

/* Dividers */
hr {
    border-color: #DCE5EF;
}

</style>
""", unsafe_allow_html=True)
# Dashboard Header
header_col1, header_col2 = st.columns([3, 1])

with header_col1:
    st.markdown("""
        <div style="padding: 10px 0 20px 0;">
            <div style="
                color: #64748B;
                font-size: 13px;
                font-weight: 700;
                letter-spacing: 2px;
                text-transform: uppercase;">
                ECONOMIC INTELLIGENCE PLATFORM
            </div>
            <div style="
                color: #163A5F;
                font-size: 42px;
                font-weight: 850;
                margin-top: 5px;">
                EconScope
            </div>
            <div style="
                color: #526579;
                font-size: 16px;
                margin-top: 5px;">
                Comparative Economic Analysis | Iran · Türkiye · Saudi Arabia
            </div>
        </div>
    """, unsafe_allow_html=True)

with header_col2:
    st.markdown("""
        <div style="
            background: #FFFFFF;
            border: 1px solid #E3EAF2;
            border-radius: 12px;
            padding: 18px;
            text-align: center;
            margin-top: 15px;">
            <div style="color: #64748B; font-size: 12px;">
                DATA SOURCE
            </div>
            <div style="
                color: #163A5F;
                font-size: 19px;
                font-weight: 800;
                margin-top: 5px;">
                World Bank
            </div>
            <div style="color: #64748B; font-size: 11px;">
                Open Data
            </div>
        </div>
    """, unsafe_allow_html=True)

st.divider()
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
overview_tab, trends_tab, decade_tab, yearly_tab, ranking_tab, score_tab, sensitivity_tab = st.tabs(
    [
        "Overview",
        "Historical Trends",
        "Decade Comparison",
        "Yearly Changes",
        "Country Ranking",
        "Performance Score",
        "Sensitivity Analysis"
    ]
)


# Overview
with overview_tab:
    st.header(f"{selected_indicator} Overview")

    # Latest available data for each country
    latest_data = (
        filtered_df.sort_values("year")
        .groupby("country_code")
        .tail(1)
    )

    previous_data = (
        filtered_df.sort_values("year")
        .groupby("country_code")
        .nth(-2)
        .reset_index()
    )

    st.subheader("Latest Economic Indicators")

    columns = st.columns(max(len(latest_data), 1))

    for column, (_, row) in zip(columns, latest_data.iterrows()):

        country_previous = previous_data[
            previous_data["country_code"] == row["country_code"]
        ]

        if not country_previous.empty:
            previous_value = country_previous.iloc[0]["value"]

            change = row["value"] - previous_value

            if previous_value != 0:
                percentage_change = (
                    (row["value"] - previous_value)
                    / abs(previous_value)
                ) * 100
                delta_text = f"{percentage_change:+.2f}%"
            else:
                delta_text = f"{change:+.2f}"

        else:
            delta_text = None

        column.metric(
            label=row["country_name"],
            value=format_value(row["value"]),
            delta=delta_text,
            help=f"Latest available year: {int(row['year'])}"
        )

        column.caption(f"Latest data: {int(row['year'])}")

    st.divider()

    # Statistical Summary
    st.subheader("Economic Performance Summary")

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

    else:
        st.info("Statistical summary is not available.")

    st.divider()

    # Historical Data
    st.subheader("Historical Economic Data")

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

    country_colors = {
        "Iran": "#2E86AB",
        "Turkey": "#E07A5F",
        "Saudi Arabia": "#2A9D8F"
    }

    fig = px.line(
        filtered_df,
        x="year",
        y="value",
        color="country_name",
        markers=True,
        color_discrete_map=country_colors,
        title=f"{selected_indicator} by Country",
        labels={
            "year": "Year",
            "value": f"Value ({config['unit']})",
            "country_name": "Country"
        },
        template="plotly_white"
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7),
        hovertemplate=(
            "<b>%{fullData.name}</b><br>"
            "Year: %{x}<br>"
            "Value: %{y:,.2f}<extra></extra>"
        )
    )

    fig.update_layout(
        height=520,
        hovermode="x unified",
        legend_title_text="Country",
        title={
            "x": 0.5,
            "xanchor": "center",
            "font": {"size": 20, "color": "#163A5F"}
        },
        font=dict(
            family="Arial",
            color="#526579",
            size=13
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        xaxis=dict(
            showgrid=False,
            title="Year",
            dtick=2
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E8EEF5",
            zeroline=False
        ),
        margin=dict(l=20, r=20, t=70, b=30)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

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


# Sensitivity Analysis
with sensitivity_tab:
    st.header("Economic Performance Weight Sensitivity")

    st.markdown(
        "This analysis evaluates how different indicator-weight combinations "
        "affect the economic performance scores of Iran, Türkiye, and Saudi Arabia."
    )

    detailed_file = GOLD_DIR / "sensitivity_analysis_detailed.csv"

    if detailed_file.exists():
        sensitivity_df = pd.read_csv(detailed_file)

        # Compare Türkiye and Saudi Arabia
        comparison = sensitivity_df[
            sensitivity_df["country_code"].isin(["TUR", "SAU"])
        ]

        score_comparison = comparison.pivot(
            index="scenario",
            columns="country_code",
            values="overall_score"
        ).reset_index()

        weights = (
            comparison[
                [
                    "scenario",
                    "inflation_weight",
                    "growth_weight",
                    "income_weight"
                ]
            ]
            .drop_duplicates("scenario")
        )

        results = score_comparison.merge(
            weights,
            on="scenario"
        )

        results["score_difference"] = (
            results["TUR"] - results["SAU"]
        ).round(2)

        results["winner"] = results.apply(
            lambda row: (
                "Türkiye" if row["score_difference"] > 0
                else "Saudi Arabia" if row["score_difference"] < 0
                else "Tie"
            ),
            axis=1
        )

        # Scenario win statistics
        turkey_wins = (results["winner"] == "Türkiye").sum()
        saudi_wins = (results["winner"] == "Saudi Arabia").sum()
        ties = (results["winner"] == "Tie").sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Türkiye Wins", turkey_wins)
        col2.metric("Saudi Arabia Wins", saudi_wins)
        col3.metric("Ties", ties)

        st.divider()

        # Average score difference by GDP growth weight
        st.subheader("Impact of GDP Growth Weight")

        trend = (
            results.groupby("growth_weight")["score_difference"]
            .mean()
            .reset_index()
        )

        fig = px.line(
            trend,
            x="growth_weight",
            y="score_difference",
            markers=True,
            title="Türkiye vs Saudi Arabia Across GDP Growth Weights",
            labels={
                "growth_weight": "GDP Growth Weight (%)",
                "score_difference": "Türkiye Score - Saudi Arabia Score"
            },
            template="plotly_white"
        )

        fig.add_hline(
            y=0,
            line_dash="dash",
            line_color="gray",
            annotation_text="Equal Performance"
        )

        fig.update_layout(
            title_x=0.5,
            xaxis=dict(dtick=10, ticksuffix="%"),
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "Positive values indicate an advantage for Türkiye; "
            "negative values indicate an advantage for Saudi Arabia."
        )

        st.divider()

        # Detailed scenario results
        st.subheader("Detailed Scenario Results")
        # Interactive GDP Growth Weight Filter
        selected_growth_weight = st.select_slider(
            "Select GDP Growth Weight (%)",
            options=sorted(results["growth_weight"].unique()),
            value=100
        )

        filtered_results = results[
            results["growth_weight"] == selected_growth_weight
        ]

        st.info(
            f"Showing {len(filtered_results)} scenarios "
            f"with GDP Growth Weight = {selected_growth_weight}%"
        )
        display_df = filtered_results[
            [
                "scenario",
                "inflation_weight",
                "growth_weight",
                "income_weight",
                "TUR",
                "SAU",
                "score_difference",
                "winner"
            ]
        ].rename(
            columns={
                "scenario": "Scenario",
                "inflation_weight": "Inflation Weight (%)",
                "growth_weight": "GDP Growth Weight (%)",
                "income_weight": "Income Weight (%)",
                "TUR": "Türkiye Score",
                "SAU": "Saudi Arabia Score",
                "score_difference": "Score Difference",
                "winner": "Winner"
            }
        )

        st.dataframe(
            display_df.sort_values("Scenario"),
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Methodology and Limitations")

        st.markdown(
            """
            - 66 weight combinations were evaluated.
            - Indicator scores are normalized using the Min-Max method.
            - The composite score uses inflation, GDP growth, and GDP per capita (PPP).
            - Each scenario assigns a different weight to these three indicators.
            - Results are relative comparisons among Iran, Türkiye, and Saudi Arabia.
            - Winning percentages represent the tested weight combinations,
              not the probability of a country being economically superior.
            """
        )
        st.divider()

        # Custom Weight Scenario Analysis
        st.subheader("Build Your Own Economic Scenario")

        st.markdown(
            "Adjust the importance of each economic indicator "
            "to calculate a custom performance ranking."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            inflation_weight = st.slider(
                "Inflation Weight",
                min_value=0,
                max_value=100,
                value=33,
                step=1
            )

        with col2:
            growth_weight = st.slider(
                "GDP Growth Weight",
                min_value=0,
                max_value=100,
                value=33,
                step=1
            )

        with col3:
            income_weight = st.slider(
                "GDP per Capita PPP Weight",
                min_value=0,
                max_value=100,
                value=34,
                step=1
            )

        total_weight = (
            inflation_weight + growth_weight + income_weight
        )

        if total_weight == 0:
            st.warning("At least one weight must be greater than zero.")

        else:
            normalized_weights = {
                "inflation": inflation_weight / total_weight,
                "gdp_growth": growth_weight / total_weight,
                "gdp_per_capita_ppp": income_weight / total_weight
            }

            st.caption(
                f"Normalized weights: "
                f"Inflation {normalized_weights['inflation'] * 100:.1f}% | "
                f"GDP Growth {normalized_weights['gdp_growth'] * 100:.1f}% | "
                f"Income PPP {normalized_weights['gdp_per_capita_ppp'] * 100:.1f}%"
            )

            score_file = GOLD_DIR / "economic_performance_score.csv"

            if score_file.exists():
                custom_df = pd.read_csv(score_file)

                custom_df["custom_score"] = (
                    custom_df["inflation"] * normalized_weights["inflation"]
                    + custom_df["gdp_growth"] * normalized_weights["gdp_growth"]
                    + custom_df["gdp_per_capita_ppp"] * normalized_weights["gdp_per_capita_ppp"]
                ).round(2)

                custom_df = custom_df.sort_values(
                    "custom_score",
                    ascending=False
                ).reset_index(drop=True)

                custom_df["custom_rank"] = custom_df.index + 1

                st.subheader("Custom Economic Ranking")

                fig = px.bar(
                    custom_df.sort_values("custom_score"),
                    x="custom_score",
                    y="country",
                    orientation="h",
                    text="custom_score",
                    title="Economic Performance Under Your Selected Weights",
                    labels={
                        "custom_score": "Custom Score (0-100)",
                        "country": "Country"
                    },
                    template="plotly_white"
                )

                fig.update_layout(
                    xaxis_range=[0, 100],
                    title_x=0.5
                )

                st.plotly_chart(fig, use_container_width=True)

                st.dataframe(
                    custom_df[
                        [
                            "country",
                            "inflation",
                            "gdp_growth",
                            "gdp_per_capita_ppp",
                            "custom_score",
                            "custom_rank"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.warning("Performance score file not found. Run the pipeline.")
    else:
        st.warning(
            "Sensitivity analysis data not found. "
            "Run the sensitivity analysis scripts first."
        )
