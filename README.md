# EconScope

**An Economic Intelligence Dashboard for Comparative Economic Analysis**

EconScope is a data-driven economic analysis project designed to collect, process, analyze, and visualize economic indicators across Iran, Türkiye, and Saudi Arabia.

The project uses World Bank Open Data and follows a Bronze–Silver–Gold data architecture to transform raw economic data into analytical insights and interactive visualizations.

## Dashboard Preview

![EconScope Dashboard](docs/images/dashboard.png)


## Key Features

- Automated data ingestion from the World Bank Open Data API.
- Bronze–Silver–Gold data processing architecture.
- Data cleaning and quality validation.
- Statistical analysis of economic indicators.
- Historical trend and decade-based comparisons.
- Year-over-year percentage change analysis.
- Comparative country rankings.
- Experimental composite Economic Performance Score.
- Interactive dashboard with country, indicator, and year filters.
- Automated data pipeline.

## Countries Covered

- Iran
- Türkiye
- Saudi Arabia

## Economic Indicators

| Indicator | Description |
|---|---|
| Inflation | Annual consumer price inflation (%) |
| GDP Growth | Annual GDP growth (%) |
| GDP per Capita | GDP per capita (Current US$) |

**Data Period:** 2000–2025

**Data Source:** [World Bank Open Data](https://data.worldbank.org/)

## Data Architecture

EconScope implements a Bronze–Silver–Gold architecture:

| Layer | Description | Storage |
|---|---|---|
| Bronze | Raw data retrieved from the World Bank API | JSON |
| Silver | Cleaned and structured economic data | CSV |
| Gold | Statistical summaries, trends, rankings, and performance scores | CSV |

### Pipeline Workflow

1. **Extraction:** Retrieve economic indicators through the World Bank API.
2. **Transformation:** Clean data, handle missing values, and prepare structured datasets.
3. **Analysis:** Generate statistical summaries, trend comparisons, and country rankings.
4. **Scoring:** Calculate an experimental composite economic performance score.
5. **Visualization:** Present analytical results through an interactive Streamlit dashboard.

## Economic Performance Score

EconScope includes an experimental composite scoring model based on three indicators:

- Inflation (lower is better).
- GDP Growth (higher is better).
- GDP per Capita (higher is better).

The indicators are normalized using Min-Max normalization and combined with equal weights to produce a score between 0 and 100.

**Note:** This score is an experimental comparative index, not an official measure of economic welfare or development. Results depend on the selected countries, indicators, time period, and weighting methodology.

## Technology Stack

- **Python** – Core programming language.
- **Pandas** – Data manipulation and analysis.
- **Requests** – API integration.
- **Streamlit** – Interactive dashboard.
- **Plotly** – Data visualization.
- **Unittest** – Data quality testing.
- **World Bank Open Data API** – Economic data source.

## Project Structure

```text
EconScope/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── gold/
│
├── src/
│   ├── ingestion/
│   │   └── world_bank.py
│   │
│   ├── processing/
│   │   └── clean_indicators.py
│   │
│   ├── analysis/
│   │   ├── indicator_analysis.py
│   │   ├── trend_analysis.py
│   │   └── performance_score.py
│   │
│   └── pipeline.py
│
├── dashboard/
│   └── app.py
│
├── tests/
│   └── test_data_quality.py
│
├── docs/
├── requirements.txt
└── README.md
```

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/EconScope.git
cd EconScope
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows (Git Bash):**
```bash
source .venv/Scripts/activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Complete Data Pipeline

```bash
python -m src.pipeline
```

This command executes data ingestion, cleaning, statistical analysis, trend analysis, and performance scoring.

### 5. Run Data Quality Tests

```bash
python -m unittest discover -s tests -v
```

### 6. Launch the Dashboard

```bash
streamlit run dashboard/app.py
```

## Dashboard Sections

The interactive dashboard provides:

- **Overview:** Key economic indicators and statistical summaries.
- **Historical Trends:** Long-term economic indicator comparisons.
- **Decade Comparison:** Comparison of average indicators across decades.
- **Yearly Changes:** Year-over-year percentage changes.
- **Country Ranking:** Comparative country rankings for each indicator.
- **Performance Score:** Experimental composite economic performance comparison.

## Future Improvements

- Expand country coverage.
- Introduce additional economic indicators.
- Implement automated scheduled data updates.
- Improve composite scoring methodology.
- Add economic forecasting capabilities.
- Expand automated testing.

## Author

**Arvin Saeedi**

Computer Engineering Student

---

*EconScope — Turning economic data into comparative insights.*