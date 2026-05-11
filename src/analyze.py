"""
Weather Forecast Analytics Module.

This module performs forecast analytics and KPI generation
for the Weather Forecast & Alert Application.

Responsibilities:
- Forecast trend analysis
- City-wise KPI generation
- Temperature analytics
- Rainfall analytics
- Wind-speed analysis
- Humidity analysis
- Weather event frequency analysis
- Forecast summary generation
- Dashboard-ready metrics preparation

Pipeline Position:
Synthetic Data Generator
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Forecast Analytics
        ↓
Alert Engine & Dashboard

Generated Outputs:
- KPI summaries
- Forecast statistics
- Weather trend insights
- Multi-city comparisons
- Risk distribution metrics

System Benefits:
- Better operational insights
- Dashboard analytics support
- Weather monitoring intelligence
- Forecast trend visibility
- Decision-support analytics

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from typing import Dict

import pandas as pd

from src.database import WeatherDatabase
from src.logger import get_logger
from src.utils import save_dataframe_to_csv

logger = get_logger(__name__)


class WeatherAnalyticsEngine:
    """
    Forecast analytics and KPI engine.
    """

    def __init__(
        self,
        output_path: str = (
            "data/processed/forecast_summary.csv"
        ),
    ) -> None:
        """
        Initialize analytics engine.

        Args:
            output_path (str):
                Forecast summary CSV output path.
        """

        self.output_path = output_path

        self.database = WeatherDatabase()

        logger.info(
            "WeatherAnalyticsEngine initialized successfully."
        )

    # =========================================================
    # LOAD WEATHER DATA
    # =========================================================
    def load_weather_data(self) -> pd.DataFrame:
        """
        Load weather data from database.

        Returns:
            pd.DataFrame:
                Weather dataframe.
        """

        logger.info(
            "Loading weather data from database..."
        )

        dataframe = (
            self.database.fetch_weather_data()
        )

        if dataframe.empty:
            raise ValueError(
                "No weather data available in database."
            )

        logger.info(
            "Weather data loaded successfully."
        )

        logger.info(
            "Dataset shape: %s",
            dataframe.shape,
        )

        return dataframe

    # =========================================================
    # CITY-WISE KPI ANALYTICS
    # =========================================================
    def generate_city_kpis(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate city-level weather KPIs.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                KPI summary dataframe.
        """

        logger.info(
            "Generating city-wise KPI analytics..."
        )

        grouped_df = (
            dataframe.groupby("city")
            .agg(
                avg_temperature_c=(
                    "temperature_c",
                    "mean",
                ),
                max_temperature_c=(
                    "temperature_c",
                    "max",
                ),
                min_temperature_c=(
                    "temperature_c",
                    "min",
                ),
                avg_humidity_percent=(
                    "humidity_percent",
                    "mean",
                ),
                avg_wind_speed_ms=(
                    "wind_speed_ms",
                    "mean",
                ),
                total_rainfall_mm=(
                    "rainfall_mm",
                    "sum",
                ),
                avg_rain_probability=(
                    "rain_probability",
                    "mean",
                ),
                avg_uv_index=(
                    "uv_index",
                    "mean",
                ),
            )
            .reset_index()
        )

        grouped_df = grouped_df.round(2)

        logger.info(
            "City KPI analytics generated successfully."
        )

        return grouped_df

    # =========================================================
    # WEATHER EVENT ANALYSIS
    # =========================================================
    def analyze_weather_events(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Analyze extreme weather event frequency.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Event frequency dataframe.
        """

        logger.info(
            "Analyzing weather event frequency..."
        )

        event_summary = (
            dataframe.groupby(
                ["city", "weather_event"]
            )
            .size()
            .reset_index(name="event_count")
        )

        logger.info(
            "Weather event analysis completed."
        )

        return event_summary

    # =========================================================
    # RISK ANALYSIS
    # =========================================================
    def generate_risk_summary(
        self,
        dataframe: pd.DataFrame,
    ) -> Dict[str, int]:
        """
        Generate weather risk statistics.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            Dict[str, int]:
                Risk metrics summary.
        """

        logger.info(
            "Generating risk analysis..."
        )

        risk_summary = {
            "heat_risk_count": int(
                (
                    dataframe["temperature_c"]
                    >= 40
                ).sum()
            ),
            "rain_risk_count": int(
                (
                    dataframe["rain_probability"]
                    >= 70
                ).sum()
            ),
            "wind_risk_count": int(
                (
                    dataframe["wind_speed_ms"]
                    >= 15
                ).sum()
            ),
            "humidity_risk_count": int(
                (
                    dataframe["humidity_percent"]
                    >= 90
                ).sum()
            ),
        }

        logger.info(
            "Risk analysis completed."
        )

        return risk_summary

    # =========================================================
    # FORECAST TREND ANALYSIS
    # =========================================================
    def generate_forecast_trends(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate time-series forecast trends.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Forecast trend dataframe.
        """

        logger.info(
            "Generating forecast trend analysis..."
        )

        dataframe["timestamp"] = pd.to_datetime(
            dataframe["timestamp"]
        )

        trend_df = (
            dataframe.groupby(
                [
                    pd.Grouper(
                        key="timestamp",
                        freq="6H",
                    ),
                    "city",
                ]
            )
            .agg(
                avg_temperature_c=(
                    "temperature_c",
                    "mean",
                ),
                avg_humidity_percent=(
                    "humidity_percent",
                    "mean",
                ),
                avg_wind_speed_ms=(
                    "wind_speed_ms",
                    "mean",
                ),
                total_rainfall_mm=(
                    "rainfall_mm",
                    "sum",
                ),
            )
            .reset_index()
        )

        trend_df = trend_df.round(2)

        logger.info(
            "Forecast trend analysis completed."
        )

        return trend_df

    # =========================================================
    # SUMMARY EXPORT
    # =========================================================
    def export_forecast_summary(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Export forecast summary CSV.

        Args:
            dataframe (pd.DataFrame):
                Forecast summary dataframe.

        Returns:
            None
        """

        logger.info(
            "Exporting forecast summary..."
        )

        save_dataframe_to_csv(
            dataframe,
            self.output_path,
        )

        logger.info(
            "Forecast summary exported successfully."
        )

    # =========================================================
    # PIPELINE SUMMARY LOGGING
    # =========================================================
    def log_analytics_summary(
        self,
        dataframe: pd.DataFrame,
        risk_summary: Dict[str, int],
    ) -> None:
        """
        Log analytics summary metrics.

        Args:
            dataframe (pd.DataFrame):
                KPI dataframe.

            risk_summary (Dict[str, int]):
                Risk summary metrics.

        Returns:
            None
        """

        logger.info(
            "========== ANALYTICS SUMMARY =========="
        )

        logger.info(
            "Cities analyzed: %d",
            dataframe["city"].nunique(),
        )

        logger.info(
            "Heat Risk Events: %d",
            risk_summary["heat_risk_count"],
        )

        logger.info(
            "Rain Risk Events: %d",
            risk_summary["rain_risk_count"],
        )

        logger.info(
            "Wind Risk Events: %d",
            risk_summary["wind_risk_count"],
        )

        logger.info(
            "Humidity Risk Events: %d",
            risk_summary[
                "humidity_risk_count"
            ],
        )

        logger.info(
            "======================================="
        )

    # =========================================================
    # COMPLETE ANALYTICS PIPELINE
    # =========================================================
    def run_pipeline(self) -> Dict[str, pd.DataFrame]:
        """
        Execute complete analytics pipeline.

        Returns:
            Dict[str, pd.DataFrame]:
                Analytics output dictionary.
        """

        logger.info(
            "Starting forecast analytics pipeline..."
        )

        dataframe = self.load_weather_data()

        city_kpis = self.generate_city_kpis(
            dataframe
        )

        weather_events = (
            self.analyze_weather_events(
                dataframe
            )
        )

        risk_summary = self.generate_risk_summary(
            dataframe
        )

        trend_analysis = (
            self.generate_forecast_trends(
                dataframe
            )
        )

        self.export_forecast_summary(
            city_kpis
        )

        self.log_analytics_summary(
            city_kpis,
            risk_summary,
        )

        logger.info(
            "Forecast analytics pipeline completed successfully."
        )

        return {
            "city_kpis": city_kpis,
            "weather_events": weather_events,
            "trend_analysis": trend_analysis,
        }


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    analytics_engine = (
        WeatherAnalyticsEngine()
    )

    analytics_outputs = (
        analytics_engine.run_pipeline()
    )

    print(
        "\nForecast Analytics Pipeline Completed.\n"
    )

    print(
        "City KPI Summary:\n"
    )

    print(
        analytics_outputs["city_kpis"].head()
    )

    print(
        "\nWeather Event Analysis:\n"
    )

    print(
        analytics_outputs["weather_events"].head()
    )
