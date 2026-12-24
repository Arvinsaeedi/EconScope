from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT_DIR / "data/processed/inflation_clean.csv"
SUMMARY_FILE = ROOT_DIR / "data/gold/inflation_summary.csv"

st.set_page_config(
    page_title="EconScope",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EconScope")
st.subheader("Economic Intelligence Dashboard")

st.markdown(
    "Explore and compare economic indicators across countries."
)

if not DATA_FILE.exists():
    st.error("Inflation data not found. Run the data pipeline first.")
    st.stop()

df = pd.read_csv(DATA_FILE)

country_names = {
    "IRN": "Iran",
    "TUR": "Turkey",
    "SAU": "Saudi Arabia"
}

df["country_name"] = df["country_code"].map(country_names)

st.sidebar.header("Dashboard Filters")

countries = st.sidebar.multiselect(
    "Select Countries",
    options=sorted(df["country_name"].dropna().unique()),
    default=sorted(df["country_name"].dropna().unique())
)

min_year = int(df["year"].min())
max_year = int(df["year"].max())

year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

filtered_df = df[
    (df["country_name"].isin(countries))
    & (df["year"].between(year_range[0], year_range[1]))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.header("Inflation Overview")

latest_data = (
    filtered_df.sort_values("year")
    .groupby("country_code")
    .tail(1)
)

cols = st.columns(max(len(latest_data), 1))

for col, (_, row) in zip(cols, latest_data.iterrows()):
    col.metric(
        label=f"{row['country_name']} - Latest Inflation",
        value=f"{row['inflation']:.2f}%"
    )

st.divider()

st.header("Inflation Rate Comparison")

fig = px.line(
    filtered_df,
    x="year",
    y="inflation",
    color="country_name",
    markers=True,
    title="Annual Inflation Rate by Country",
    labels={
        "year": "Year",
        "inflation": "Inflation Rate (%)",
        "country_name": "Country"
    }
)

fig.update_layout(
    hovermode="x unified",
    legend_title="Country"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Statistical Summary")

if SUMMARY_FILE.exists():
    summary = pd.read_csv(SUMMARY_FILE)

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

st.header("Historical Data")

st.dataframe(
    filtered_df.sort_values(
        ["country_name", "year"],
        ascending=[True, False]
    ),
    use_container_width=True,
    hide_index=True
)

st.caption("Data Source: World Bank Open Data API")
st.caption("Developed by Arvin Saeedi | EconScope")
