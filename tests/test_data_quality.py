
import unittest
from pathlib import Path

import pandas as pd


DATA_DIR = Path("data/processed")

INDICATORS = [
    "inflation",
    "gdp_growth",
    "gdp_per_capita",
    "gdp_per_capita_ppp"
]

VALID_COUNTRIES = ["IRN", "TUR", "SAU"]


class TestDataQuality(unittest.TestCase):

    def test_all_indicator_files_exist(self):
        for indicator in INDICATORS:
            file_path = DATA_DIR / f"{indicator}_clean.csv"

            with self.subTest(indicator=indicator):
                self.assertTrue(file_path.exists())

    def test_indicator_files_are_not_empty(self):
        for indicator in INDICATORS:
            file_path = DATA_DIR / f"{indicator}_clean.csv"
            df = pd.read_csv(file_path)

            with self.subTest(indicator=indicator):
                self.assertFalse(df.empty)

    def test_required_columns_exist(self):
        required_columns = [
            "country",
            "country_code",
            "year",
            "value"
        ]

        for indicator in INDICATORS:
            df = pd.read_csv(
                DATA_DIR / f"{indicator}_clean.csv"
            )

            with self.subTest(indicator=indicator):
                self.assertTrue(
                    set(required_columns).issubset(df.columns)
                )

    def test_no_missing_values(self):
        for indicator in INDICATORS:
            df = pd.read_csv(
                DATA_DIR / f"{indicator}_clean.csv"
            )

            with self.subTest(indicator=indicator):
                self.assertFalse(df.isnull().any().any())

    def test_valid_country_codes(self):
        for indicator in INDICATORS:
            df = pd.read_csv(
                DATA_DIR / f"{indicator}_clean.csv"
            )

            with self.subTest(indicator=indicator):
                self.assertTrue(
                    df["country_code"].isin(VALID_COUNTRIES).all()
                )

    def test_no_duplicate_country_year_records(self):
        for indicator in INDICATORS:
            df = pd.read_csv(
                DATA_DIR / f"{indicator}_clean.csv"
            )

            with self.subTest(indicator=indicator):
                self.assertFalse(
                    df.duplicated(
                        subset=["country_code", "year"]
                    ).any()
                )

    def test_numeric_values(self):
        for indicator in INDICATORS:
            df = pd.read_csv(
                DATA_DIR / f"{indicator}_clean.csv"
            )

            with self.subTest(indicator=indicator):
                self.assertTrue(
                    pd.api.types.is_numeric_dtype(df["value"])
                )


if __name__ == "__main__":
    unittest.main()
