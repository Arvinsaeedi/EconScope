from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data/processed"
SUMMARY_DIR = ROOT_DIR / "data/gold"

INDICATORS = {
    "Inflation Rate": {
        "file": "inflation_clean.csv",
        "summary": "inflation_summary.csv",
        "label": "Inflation Rate (%)"
    },
    "GDP Growth": {
        "file": "gdp_growth_clean.csv",
        "summary": "gdp_growth_summary.csv",
        "label": "GDP Growth (%)"
    },
    "GDP per Capita": {
        "file": "gdp_per_capita_clean.csv",
        "summary": "gdp_per_capita_summary.csv",
        "label": "GDP per Capita (Current US$)"
    }
}

COUNTRIES = {
    "IRN": "Iran",
    "TUR": "Turkey",
    "SAU": "Saudi Arabia"
}

st.set_page_config(
    page_title="EconScope",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EconScope")
st.subheader("Economic Intelligence Dashboard")
st.markdown(
    "Explore and compare economic indicators across Iran, Turkey, and Saudi Arabia."
)

st.sidebar.header("Dashboard Filters")

selected_indicator = st.sidebar.selectbox(
    "Select Economic Indicator",
    options=list(INDICATORS.keys())
)

config = INDICATORS[selected_indicator]
data_file = DATA_DIR / config["file"]
summary_file = SUMMARY_DIR / config["summary"]

if not data_file.exists():
    st.error(f"Data file not found: {data_file.name}")
    st.stop()

df = pd.read_csv(data_file)
df["country_name"] = df["country_code"].map(COUNTRIES)

available_countries = sorted(df["country_name"].dropna().unique())

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    options=available_countries,
    default=available_countries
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
    (df["country_name"].isin(selected_countries))
    & (df["year"].between(year_range[0], year_range[1]))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.header(f"{selected_indicator} Overview")

latest_data = (
    filtered_df.sort_values("year")
    .groupby("country_code")
    .tail(1)
)

columns = st.columns(max(len(latest_data), 1))

for column, (_, row) in zip(columns, latest_data.iterrows()):
    value = row["value"]

    if selected_indicator == "GDP per Capita":
        formatted_value = f"${value:,.2f}"
    else:
        formatted_value = f"{value:.2f}%"

    column.metric(
        label=f"{row['country_name']} - Latest Value",
        value=formatted_value
    )

st.divider()

st.header("Historical Comparison")

fig = px.line(
    filtered_df,
    x="year",
    y="value",
    color="country_name",
    markers=True,
    title=f"{selected_indicator} by Country",
    labels={
        "year": "Year",
        "value": config["label"],
        "country_name": "Country"
    }
)

fig.update_layout(
    hovermode="x unified",
    legend_title="Country"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Statistical Summary")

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
