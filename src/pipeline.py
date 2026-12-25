
from src.ingestion.world_bank import run_ingestion
from src.processing.clean_indicators import run_cleaning
from src.analysis.indicator_analysis import run_analysis
from src.analysis.trend_analysis import run_trend_analysis
from src.analysis.performance_score import calculate_performance_score


def main():
    print("\n" + "=" * 50)
    print("ECONSCOPE DATA PIPELINE")
    print("=" * 50)

    print("\n[1/5] Extracting data...")
    run_ingestion()

    print("\n[2/5] Cleaning data...")
    run_cleaning()

    print("\n[3/5] Running statistical analysis...")
    run_analysis()

    print("\n[4/5] Analyzing economic trends...")
    run_trend_analysis()

    print("\n[5/5] Calculating economic performance scores...")
    calculate_performance_score()

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if __name__ == "__main__":
    main()

