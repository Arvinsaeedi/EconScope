# EconScope

An Economic Intelligence Dashboard for analyzing and comparing economic indicators across Iran, Turkey, and Saudi Arabia.

## Project Overview

EconScope collects economic data from the World Bank Open Data API, processes it through a Bronze-Silver-Gold architecture, and presents interactive visualizations.

## Countries

- Iran
- Turkey
- Saudi Arabia

## Economic Indicators

- Inflation Rate (%)
- GDP Growth (%)
- GDP per Capita (Current US$)

## Data Architecture

- **Bronze:** Raw data stored as JSON.
- **Silver:** Cleaned data stored as CSV.
- **Gold:** Aggregated statistical summaries.

## Technology Stack

- Python
- Pandas
- Requests
- Streamlit
- Plotly
- World Bank Open Data API

## Project Structure

    EconScope/
    ├── data/
    │   ├── raw/
    │   ├── processed/
    │   └── gold/
    ├── src/
    │   ├── ingestion/
    │   ├── processing/
    │   └── analysis/
    ├── dashboard/
    │   └── app.py
    ├── tests/
    ├── docs/
    ├── README.md
    └── requirements.txt

## How to Run

### 1. Install Dependencies

    pip install -r requirements.txt

### 2. Collect Raw Data

    python -m src.ingestion.world_bank

### 3. Clean Data

    python -m src.processing.clean_indicators

### 4. Generate Statistical Analysis

    python -m src.analysis.indicator_analysis

### 5. Launch Dashboard

    streamlit run dashboard/app.py

## Current Features

- Automated data collection.
- Bronze-Silver-Gold data pipeline.
- Statistical analysis.
- Interactive country and year filters.
- Historical comparison charts.
- Statistical summary tables.

## Future Plans

- Expand country coverage.
- Add more economic indicators.
- Implement automated data updates.
- Develop advanced statistical analysis.
- Add economic trend forecasting.

## Author

**Arvin Saeedi**
