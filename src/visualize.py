"""
Weather Visualization Module.

This module generates operational weather charts,
forecast analytics visualizations, alert distributions,
and dashboard-ready plots for the
Weather Forecast & Alert Application.

Responsibilities:
- Temperature trend visualization
- Rainfall forecast charts
- Wind-speed analytics
- Humidity analysis
- Multi-city comparison charts
- Alert distribution visualization
- Export chart images
- Dashboard-ready Plotly figures

Pipeline Position:
Synthetic Data Generator
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Forecast Analytics
        ↓
Visualization Engine
        ↓
Dashboard & Reports

Generated Visualizations:
- temperature_trend.png
- humidity_analysis.png
- rainfall_forecast.png
- wind_analysis.png
- city_comparison.png

System Benefits:
- Interactive weather analytics
- Forecast monitoring dashboards
- Visual operational intelligence
- Alert pattern visibility
- Multi-city comparison support

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

from src.database import WeatherDatabase
from src.logger import get_logger
from src.utils import ensure_directory

logger = get_logger(__name__)


class WeatherVisualizer:
    """
    Generate weather forecast visualizations.
    """

    def __init__(
        self,
        output_dir: str = "outputs/charts",
    ) -> None:
        """
        Initialize visualization engine.

        Args:
            output_dir (str):
                Chart export directory.
        """

        self.output_dir = output_dir

        ensure_directory(self.output_dir)

        self.database = WeatherDatabase()

        logger.info(
            "WeatherVisualizer initialized successfully."
        )

    # =========================================================
    # LOAD DATA
    # =========================================================
    def load_weather_data(self) -> pd.DataFrame:
        """
        Load weather data from database.

        Returns:
            pd.DataFrame:
                Weather dataframe.
        """

        logger.info(
            "Loading weather data for visualization..."
        )

        dataframe = (
            self.database.fetch_weather_data()
        )

        if dataframe.empty:
            raise ValueError(
                "No weather data available for visualization."
            )

        dataframe["timestamp"] = pd.to_datetime(
            dataframe["timestamp"]
        )

        logger.info(
            "Weather data loaded successfully."
        )

        return dataframe

    # =========================================================
    # TEMPERATURE TREND CHART
    # =========================================================
    def generate_temperature_trend_chart(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Generate temperature trend visualization.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating temperature trend chart..."
        )

        figure = px.line(
            dataframe,
            x="timestamp",
            y="temperature_c",
            color="city",
            title="Temperature Forecast Trend",
        )

        output_path = (
            f"{self.output_dir}/"
            f"temperature_trend.png"
        )

        figure.write_image(output_path)

        logger.info(
            "Temperature trend chart exported successfully."
        )

    # =========================================================
    # HUMIDITY ANALYSIS CHART
    # =========================================================
    def generate_humidity_chart(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Generate humidity analysis chart.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating humidity analysis chart..."
        )

        figure = px.box(
            dataframe,
            x="city",
            y="humidity_percent",
            color="city",
            title="Humidity Distribution Analysis",
        )

        output_path = (
            f"{self.output_dir}/"
            f"humidity_analysis.png"
        )

        figure.write_image(output_path)

        logger.info(
            "Humidity analysis chart exported successfully."
        )

    # =========================================================
    # RAINFALL FORECAST CHART
    # =========================================================
    def generate_rainfall_chart(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Generate rainfall forecast chart.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating rainfall forecast chart..."
        )

        rainfall_summary = (
            dataframe.groupby("city")[
                "rainfall_mm"
            ]
            .sum()
            .reset_index()
        )

        figure = px.bar(
            rainfall_summary,
            x="city",
            y="rainfall_mm",
            color="city",
            title="Total Rainfall Forecast",
        )

        output_path = (
            f"{self.output_dir}/"
            f"rainfall_forecast.png"
        )

        figure.write_image(output_path)

        logger.info(
            "Rainfall forecast chart exported successfully."
        )

    # =========================================================
    # WIND ANALYSIS CHART
    # =========================================================
    def generate_wind_chart(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Generate wind-speed analysis chart.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating wind-speed analysis chart..."
        )

        figure = px.scatter(
            dataframe,
            x="temperature_c",
            y="wind_speed_ms",
            color="city",
            title="Wind Speed vs Temperature",
        )

        output_path = (
            f"{self.output_dir}/"
            f"wind_analysis.png"
        )

        figure.write_image(output_path)

        logger.info(
            "Wind analysis chart exported successfully."
        )

    # =========================================================
    # CITY COMPARISON CHART
    # =========================================================
    def generate_city_comparison_chart(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Generate city comparison chart.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating city comparison chart..."
        )

        comparison_df = (
            dataframe.groupby("city")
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
            )
            .reset_index()
        )

        figure = px.bar(
            comparison_df,
            x="city",
            y="avg_temperature_c",
            color="city",
            title="Average Temperature Comparison",
        )

        output_path = (
            f"{self.output_dir}/"
            f"city_comparison.png"
        )

        figure.write_image(output_path)

        logger.info(
            "City comparison chart exported successfully."
        )

    # =========================================================
    # ALERT DISTRIBUTION CHART
    # =========================================================
    def generate_alert_distribution_chart(
        self,
    ) -> None:
        """
        Generate alert distribution visualization.

        Returns:
            None
        """

        logger.info(
            "Generating alert distribution chart..."
        )

        alert_df = (
            self.database.fetch_alert_logs()
        )

        if alert_df.empty:

            logger.warning(
                "No alert data available for chart generation."
            )

            return

        alert_summary = (
            alert_df.groupby("alert_type")
            .size()
            .reset_index(name="count")
        )

        plt.figure(figsize=(10, 6))

        plt.pie(
            alert_summary["count"],
            labels=alert_summary["alert_type"],
            autopct="%1.1f%%",
        )

        plt.title(
            "Weather Alert Distribution"
        )

        output_path = (
            f"{self.output_dir}/"
            f"alert_distribution.png"
        )

        plt.savefig(
            output_path,
            bbox_inches="tight",
        )

        plt.close()

        logger.info(
            "Alert distribution chart exported successfully."
        )

    # =========================================================
    # VISUALIZATION SUMMARY
    # =========================================================
    def log_visualization_summary(
        self,
    ) -> None:
        """
        Log generated chart summary.

        Returns:
            None
        """

        logger.info(
            "========== VISUALIZATION SUMMARY =========="
        )

        generated_files = list(
            Path(self.output_dir).glob("*")
        )

        for file in generated_files:

            logger.info(
                "Generated Chart: %s",
                file.name,
            )

        logger.info(
            "==========================================="
        )

    # =========================================================
    # COMPLETE VISUALIZATION PIPELINE
    # =========================================================
    def run_pipeline(self) -> None:
        """
        Execute complete visualization pipeline.

        Returns:
            None
        """

        logger.info(
            "Starting visualization pipeline..."
        )

        dataframe = self.load_weather_data()

        self.generate_temperature_trend_chart(
            dataframe
        )

        self.generate_humidity_chart(
            dataframe
        )

        self.generate_rainfall_chart(
            dataframe
        )

        self.generate_wind_chart(
            dataframe
        )

        self.generate_city_comparison_chart(
            dataframe
        )

        self.generate_alert_distribution_chart()

        self.log_visualization_summary()

        logger.info(
            "Visualization pipeline completed successfully."
        )


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    visualizer = WeatherVisualizer()

    visualizer.run_pipeline()

    print(
        "\nWeather Visualization Pipeline Completed.\n"
    )

    print(
        "Charts exported successfully to:"
    )

    print(
        "outputs/charts/"
    )
