"""
Weather Data Preprocessing Module.

This module handles cleaning, validation, normalization,
and preprocessing of synthetic weather datasets used in the
Weather Forecast & Alert Application.

Responsibilities:
- Missing value handling
- Duplicate record removal
- Timestamp normalization
- Data type conversion
- Outlier handling
- Unit consistency validation
- Weather metric validation
- Feature engineering preparation

Pipeline Position:
Synthetic Data Generator
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Analytics & Alert Engine

Benefits:
- Cleaner analytics
- More reliable alerts
- Better dashboard outputs
- Improved database consistency
- Reduced downstream errors

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from typing import List

import pandas as pd

from src.logger import get_logger
from src.utils import (
    load_csv_data,
    save_dataframe_to_csv,
    validate_dataframe,
)

logger = get_logger(__name__)


class WeatherDataPreprocessor:
    """
    Preprocess synthetic weather datasets.
    """

    def __init__(
        self,
        input_path: str = "data/raw/synthetic_weather.csv",
        output_path: str = "data/processed/cleaned_weather.csv",
    ) -> None:
        """
        Initialize weather data preprocessor.

        Args:
            input_path (str):
                Raw dataset path.

            output_path (str):
                Cleaned dataset output path.
        """

        self.input_path = input_path
        self.output_path = output_path

        self.required_columns: List[str] = [
            "city",
            "timestamp",
            "temperature_c",
            "humidity_percent",
            "wind_speed_ms",
            "rain_probability",
            "rainfall_mm",
            "uv_index",
            "pressure_hpa",
        ]

        logger.info(
            "WeatherDataPreprocessor initialized successfully."
        )

    # =========================================================
    # LOAD DATA
    # =========================================================
    def load_dataset(self) -> pd.DataFrame:
        """
        Load raw weather dataset.

        Returns:
            pd.DataFrame:
                Raw weather dataframe.
        """

        logger.info(
            "Loading raw weather dataset..."
        )

        dataframe = load_csv_data(
            self.input_path
        )

        logger.info(
            "Raw dataset loaded successfully."
        )

        logger.info(
            "Dataset shape: %s",
            dataframe.shape,
        )

        return dataframe

    # =========================================================
    # DATA VALIDATION
    # =========================================================
    def validate_dataset(
        self,
        dataframe: pd.DataFrame,
    ) -> bool:
        """
        Validate dataset structure.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            bool:
                Validation result.
        """

        logger.info(
            "Validating dataset columns..."
        )

        is_valid = validate_dataframe(
            dataframe,
            self.required_columns,
        )

        if is_valid:
            logger.info(
                "Dataset validation successful."
            )

        return is_valid

    # =========================================================
    # REMOVE DUPLICATES
    # =========================================================
    def remove_duplicates(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Remove duplicate weather records.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Cleaned dataframe.
        """

        initial_count = len(dataframe)

        dataframe = dataframe.drop_duplicates()

        removed_count = (
            initial_count - len(dataframe)
        )

        logger.info(
            "Removed duplicate rows: %d",
            removed_count,
        )

        return dataframe

    # =========================================================
    # HANDLE MISSING VALUES
    # =========================================================
    def handle_missing_values(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Handle missing values in dataset.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Cleaned dataframe.
        """

        logger.info(
            "Handling missing values..."
        )

        numeric_columns = [
            "temperature_c",
            "humidity_percent",
            "wind_speed_ms",
            "rain_probability",
            "rainfall_mm",
            "uv_index",
            "pressure_hpa",
        ]

        for column in numeric_columns:

            if column in dataframe.columns:

                missing_count = (
                    dataframe[column]
                    .isnull()
                    .sum()
                )

                if missing_count > 0:

                    dataframe[column] = (
                        dataframe[column]
                        .fillna(
                            dataframe[column].median()
                        )
                    )

                    logger.info(
                        "Filled missing values in '%s': %d",
                        column,
                        missing_count,
                    )

        dataframe = dataframe.fillna(
            "Unknown"
        )

        logger.info(
            "Missing value handling completed."
        )

        return dataframe

    # =========================================================
    # TIMESTAMP NORMALIZATION
    # =========================================================
    def normalize_timestamps(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Normalize timestamp format.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Dataframe with normalized timestamps.
        """

        logger.info(
            "Normalizing timestamps..."
        )

        dataframe["timestamp"] = pd.to_datetime(
            dataframe["timestamp"],
            errors="coerce",
        )

        invalid_timestamps = (
            dataframe["timestamp"]
            .isnull()
            .sum()
        )

        if invalid_timestamps > 0:

            logger.warning(
                "Invalid timestamps removed: %d",
                invalid_timestamps,
            )

            dataframe = dataframe.dropna(
                subset=["timestamp"]
            )

        dataframe["timestamp"] = (
            dataframe["timestamp"]
            .dt.strftime("%Y-%m-%d %H:%M:%S")
        )

        logger.info(
            "Timestamp normalization completed."
        )

        return dataframe

    # =========================================================
    # WEATHER VALUE VALIDATION
    # =========================================================
    def validate_weather_ranges(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Validate weather metric ranges.

        Outlier values are clipped to realistic
        operational ranges.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Cleaned dataframe.
        """

        logger.info(
            "Validating weather metric ranges..."
        )

        validation_rules = {
            "temperature_c": (-10, 60),
            "humidity_percent": (0, 100),
            "wind_speed_ms": (0, 60),
            "rain_probability": (0, 100),
            "rainfall_mm": (0, 500),
            "uv_index": (0, 15),
            "pressure_hpa": (850, 1100),
        }

        for column, (
            min_value,
            max_value,
        ) in validation_rules.items():

            if column in dataframe.columns:

                dataframe[column] = (
                    dataframe[column]
                    .clip(
                        lower=min_value,
                        upper=max_value,
                    )
                )

        logger.info(
            "Weather range validation completed."
        )

        return dataframe

    # =========================================================
    # FEATURE ENGINEERING
    # =========================================================
    def create_derived_features(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Create derived analytical features.

        Features:
        - heat_risk
        - rain_risk
        - wind_risk
        - humidity_risk

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Enhanced dataframe.
        """

        logger.info(
            "Creating derived analytical features..."
        )

        dataframe["heat_risk"] = (
            dataframe["temperature_c"] >= 40
        )

        dataframe["rain_risk"] = (
            dataframe["rain_probability"] >= 70
        )

        dataframe["wind_risk"] = (
            dataframe["wind_speed_ms"] >= 15
        )

        dataframe["humidity_risk"] = (
            dataframe["humidity_percent"] >= 90
        )

        logger.info(
            "Derived feature generation completed."
        )

        return dataframe

    # =========================================================
    # SORT DATASET
    # =========================================================
    def sort_dataset(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Sort weather dataset.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Sorted dataframe.
        """

        dataframe = dataframe.sort_values(
            by=["city", "timestamp"]
        )

        logger.info(
            "Dataset sorted successfully."
        )

        return dataframe

    # =========================================================
    # EXPORT CLEANED DATA
    # =========================================================
    def export_cleaned_dataset(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Export cleaned weather dataset.

        Args:
            dataframe (pd.DataFrame):
                Processed dataframe.

        Returns:
            None
        """

        save_dataframe_to_csv(
            dataframe,
            self.output_path,
        )

        logger.info(
            "Cleaned dataset exported successfully."
        )

    # =========================================================
    # COMPLETE PREPROCESSING PIPELINE
    # =========================================================
    def run_pipeline(self) -> pd.DataFrame:
        """
        Execute complete preprocessing pipeline.

        Returns:
            pd.DataFrame:
                Final cleaned dataframe.
        """

        logger.info(
            "Starting weather preprocessing pipeline..."
        )

        dataframe = self.load_dataset()

        if not self.validate_dataset(
            dataframe
        ):
            raise ValueError(
                "Dataset validation failed."
            )

        dataframe = self.remove_duplicates(
            dataframe
        )

        dataframe = self.handle_missing_values(
            dataframe
        )

        dataframe = self.normalize_timestamps(
            dataframe
        )

        dataframe = self.validate_weather_ranges(
            dataframe
        )

        dataframe = self.create_derived_features(
            dataframe
        )

        dataframe = self.sort_dataset(
            dataframe
        )

        self.export_cleaned_dataset(
            dataframe
        )

        logger.info(
            "Weather preprocessing pipeline completed successfully."
        )

        logger.info(
            "Final dataset shape: %s",
            dataframe.shape,
        )

        return dataframe


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    preprocessor = WeatherDataPreprocessor()

    cleaned_df = preprocessor.run_pipeline()

    print("\nCleaned Weather Dataset Preview:\n")

    print(cleaned_df.head())

    print("\nFinal Dataset Shape:", cleaned_df.shape)
