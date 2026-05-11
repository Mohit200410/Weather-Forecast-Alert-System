"""
Weather Data Ingestion Module.

This module handles ingestion of processed weather datasets
into the SQLite database for the
Weather Forecast & Alert Application.

Responsibilities:
- Load cleaned weather dataset
- Validate ingestion-ready schema
- Insert weather records into SQLite
- Prevent duplicate ingestion
- Support batch insertion
- Maintain ingestion logging
- Enable downstream analytics and alerts

Pipeline Position:
Synthetic Data Generator
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Analytics & Alert Engine
        ↓
Dashboard & Reporting

System Benefits:
- Centralized weather storage
- Persistent historical forecast records
- Faster dashboard queries
- Improved analytics workflows
- Structured alert evaluation pipeline

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from typing import List

import pandas as pd

from src.database import WeatherDatabase
from src.logger import get_logger
from src.utils import (
    load_csv_data,
    validate_dataframe,
)

logger = get_logger(__name__)


class WeatherDataIngestion:
    """
    Weather dataset ingestion pipeline.
    """

    def __init__(
        self,
        input_path: str = (
            "data/processed/cleaned_weather.csv"
        ),
    ) -> None:
        """
        Initialize ingestion pipeline.

        Args:
            input_path (str):
                Path to cleaned dataset.
        """

        self.input_path = input_path

        self.database = WeatherDatabase()

        self.required_columns: List[str] = [
            "city",
            "state",
            "country",
            "latitude",
            "longitude",
            "timezone",
            "climate_type",
            "timestamp",
            "temperature_c",
            "humidity_percent",
            "wind_speed_ms",
            "rain_probability",
            "rainfall_mm",
            "uv_index",
            "pressure_hpa",
            "weather_event",
        ]

        logger.info(
            "WeatherDataIngestion initialized successfully."
        )

    # =========================================================
    # LOAD CLEANED DATASET
    # =========================================================
    def load_dataset(self) -> pd.DataFrame:
        """
        Load cleaned weather dataset.

        Returns:
            pd.DataFrame:
                Cleaned weather dataframe.
        """

        logger.info(
            "Loading cleaned weather dataset..."
        )

        dataframe = load_csv_data(
            self.input_path
        )

        logger.info(
            "Dataset loaded successfully."
        )

        logger.info(
            "Dataset shape: %s",
            dataframe.shape,
        )

        return dataframe

    # =========================================================
    # VALIDATE INGESTION DATA
    # =========================================================
    def validate_ingestion_schema(
        self,
        dataframe: pd.DataFrame,
    ) -> bool:
        """
        Validate ingestion-ready dataframe.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            bool:
                Validation result.
        """

        logger.info(
            "Validating ingestion schema..."
        )

        validation_status = validate_dataframe(
            dataframe,
            self.required_columns,
        )

        if validation_status:

            logger.info(
                "Ingestion schema validation successful."
            )

        else:

            logger.error(
                "Ingestion schema validation failed."
            )

        return validation_status

    # =========================================================
    # REMOVE EXISTING DUPLICATES
    # =========================================================
    def remove_existing_records(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Remove records already present in database.

        Duplicate criteria:
        - city
        - timestamp

        Args:
            dataframe (pd.DataFrame):
                Input dataframe.

        Returns:
            pd.DataFrame:
                Deduplicated dataframe.
        """

        logger.info(
            "Checking for existing database records..."
        )

        existing_data = (
            self.database.fetch_weather_data()
        )

        if existing_data.empty:

            logger.info(
                "No existing database records found."
            )

            return dataframe

        existing_keys = set(
            zip(
                existing_data["city"],
                existing_data["timestamp"],
            )
        )

        dataframe["record_key"] = list(
            zip(
                dataframe["city"],
                dataframe["timestamp"],
            )
        )

        filtered_dataframe = dataframe[
            ~dataframe["record_key"].isin(
                existing_keys
            )
        ].copy()

        filtered_dataframe = (
            filtered_dataframe.drop(
                columns=["record_key"]
            )
        )

        removed_count = (
            len(dataframe)
            - len(filtered_dataframe)
        )

        logger.info(
            "Duplicate records removed: %d",
            removed_count,
        )

        return filtered_dataframe

    # =========================================================
    # INGEST WEATHER DATA
    # =========================================================
    def ingest_weather_data(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Insert weather dataframe into database.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        if dataframe.empty:

            logger.warning(
                "No new records available for ingestion."
            )

            return

        logger.info(
            "Starting weather data ingestion..."
        )

        self.database.insert_weather_dataframe(
            dataframe
        )

        logger.info(
            "Weather data ingestion completed successfully."
        )

    # =========================================================
    # INGESTION METRICS
    # =========================================================
    def log_ingestion_summary(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Log ingestion statistics.

        Args:
            dataframe (pd.DataFrame):
                Ingested dataframe.

        Returns:
            None
        """

        logger.info(
            "========== INGESTION SUMMARY =========="
        )

        logger.info(
            "Total ingested records: %d",
            len(dataframe),
        )

        logger.info(
            "Unique cities: %d",
            dataframe["city"].nunique(),
        )

        logger.info(
            "Time range: %s → %s",
            dataframe["timestamp"].min(),
            dataframe["timestamp"].max(),
        )

        logger.info(
            "======================================="
        )

    # =========================================================
    # COMPLETE INGESTION PIPELINE
    # =========================================================
    def run_pipeline(self) -> pd.DataFrame:
        """
        Execute complete ingestion pipeline.

        Returns:
            pd.DataFrame:
                Final ingested dataframe.
        """

        logger.info(
            "Starting weather ingestion pipeline..."
        )

        dataframe = self.load_dataset()

        if not self.validate_ingestion_schema(
            dataframe
        ):
            raise ValueError(
                "Ingestion schema validation failed."
            )

        dataframe = self.remove_existing_records(
            dataframe
        )

        self.ingest_weather_data(
            dataframe
        )

        self.log_ingestion_summary(
            dataframe
        )

        logger.info(
            "Weather ingestion pipeline completed successfully."
        )

        return dataframe


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    ingestion_pipeline = (
        WeatherDataIngestion()
    )

    ingested_df = (
        ingestion_pipeline.run_pipeline()
    )

    print("\nWeather Ingestion Completed.\n")

    print(
        "Total Records Ingested:",
        len(ingested_df),
    )

    print(
        "\nPreview of Ingested Data:\n"
    )

    print(ingested_df.head())
