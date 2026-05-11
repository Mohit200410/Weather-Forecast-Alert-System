"""
Weather Report Generator Module.

This module generates operational weather reports,
forecast summaries, alert exports, KPI reports,
and Excel dashboards for the
Weather Forecast & Alert Application.

Responsibilities:
- Export weather datasets
- Export alert summaries
- Generate KPI reports
- Create city-wise forecast reports
- Generate Excel dashboard reports
- Produce downloadable analytics outputs

Pipeline Position:
Synthetic Data Generator
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Forecast Analytics
        ↓
Alert Engine
        ↓
Report Generation
        ↓
Dashboard / API / Downloads

Generated Reports:
- weather_report.csv
- alert_summary.csv
- daily_forecast_report.csv
- kpi_summary.csv
- weather_dashboard_export.xlsx

System Benefits:
- Operational reporting
- Dashboard export support
- Historical weather analysis
- Business-ready analytics outputs
- Downloadable stakeholder reports

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict

import pandas as pd

from src.database import WeatherDatabase
from src.logger import get_logger
from src.utils import ensure_directory

logger = get_logger(__name__)


class WeatherReportGenerator:
    """
    Generate CSV and Excel weather reports.
    """

    def __init__(
        self,
        output_dir: str = "outputs/reports",
    ) -> None:
        """
        Initialize report generator.

        Args:
            output_dir (str):
                Report output directory.
        """

        self.output_dir = output_dir

        ensure_directory(self.output_dir)

        self.database = WeatherDatabase()

        logger.info(
            "WeatherReportGenerator initialized successfully."
        )

    # =========================================================
    # LOAD DATABASE DATA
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
                "No weather data available."
            )

        logger.info(
            "Weather data loaded successfully."
        )

        return dataframe

    def load_alert_data(self) -> pd.DataFrame:
        """
        Load alert data from database.

        Returns:
            pd.DataFrame:
                Alert dataframe.
        """

        logger.info(
            "Loading alert data from database..."
        )

        dataframe = (
            self.database.fetch_alert_logs()
        )

        logger.info(
            "Alert data loaded successfully."
        )

        return dataframe

    # =========================================================
    # WEATHER REPORT
    # =========================================================
    def generate_weather_report(
        self,
        weather_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate operational weather report.

        Args:
            weather_df (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Weather report dataframe.
        """

        logger.info(
            "Generating weather report..."
        )

        weather_report = weather_df.copy()

        output_path = (
            f"{self.output_dir}/weather_report.csv"
        )

        weather_report.to_csv(
            output_path,
            index=False,
        )

        logger.info(
            "Weather report exported successfully."
        )

        return weather_report

    # =========================================================
    # ALERT SUMMARY REPORT
    # =========================================================
    def generate_alert_summary(
        self,
        alert_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate alert summary report.

        Args:
            alert_df (pd.DataFrame):
                Alert dataframe.

        Returns:
            pd.DataFrame:
                Alert summary dataframe.
        """

        logger.info(
            "Generating alert summary report..."
        )

        if alert_df.empty:

            logger.warning(
                "No alerts available."
            )

            summary_df = pd.DataFrame()

        else:

            summary_df = (
                alert_df.groupby(
                    ["alert_type", "severity"]
                )
                .size()
                .reset_index(name="count")
            )

        output_path = (
            f"{self.output_dir}/alert_summary.csv"
        )

        summary_df.to_csv(
            output_path,
            index=False,
        )

        logger.info(
            "Alert summary report exported successfully."
        )

        return summary_df

    # =========================================================
    # DAILY FORECAST REPORT
    # =========================================================
    def generate_daily_forecast_report(
        self,
        weather_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate daily city-wise forecast report.

        Args:
            weather_df (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Forecast summary dataframe.
        """

        logger.info(
            "Generating daily forecast report..."
        )

        weather_df["timestamp"] = pd.to_datetime(
            weather_df["timestamp"]
        )

        weather_df["forecast_date"] = (
            weather_df["timestamp"].dt.date
        )

        forecast_summary = (
            weather_df.groupby(
                ["city", "forecast_date"]
            )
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
            )
            .reset_index()
        )

        forecast_summary = (
            forecast_summary.round(2)
        )

        output_path = (
            f"{self.output_dir}/daily_forecast_report.csv"
        )

        forecast_summary.to_csv(
            output_path,
            index=False,
        )

        logger.info(
            "Daily forecast report exported successfully."
        )

        return forecast_summary

    # =========================================================
    # KPI SUMMARY REPORT
    # =========================================================
    def generate_kpi_summary(
        self,
        weather_df: pd.DataFrame,
        alert_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate operational KPI summary.

        Args:
            weather_df (pd.DataFrame):
                Weather dataframe.

            alert_df (pd.DataFrame):
                Alert dataframe.

        Returns:
            pd.DataFrame:
                KPI summary dataframe.
        """

        logger.info(
            "Generating KPI summary..."
        )

        kpi_metrics: Dict[str, float] = {
            "total_weather_records": len(
                weather_df
            ),
            "total_alerts": len(alert_df),
            "unique_cities": weather_df[
                "city"
            ].nunique(),
            "avg_temperature_c": round(
                weather_df[
                    "temperature_c"
                ].mean(),
                2,
            ),
            "max_temperature_c": round(
                weather_df[
                    "temperature_c"
                ].max(),
                2,
            ),
            "avg_humidity_percent": round(
                weather_df[
                    "humidity_percent"
                ].mean(),
                2,
            ),
            "avg_wind_speed_ms": round(
                weather_df[
                    "wind_speed_ms"
                ].mean(),
                2,
            ),
            "total_rainfall_mm": round(
                weather_df[
                    "rainfall_mm"
                ].sum(),
                2,
            ),
        }

        kpi_df = pd.DataFrame(
            list(kpi_metrics.items()),
            columns=["metric", "value"],
        )

        output_path = (
            f"{self.output_dir}/kpi_summary.csv"
        )

        kpi_df.to_csv(
            output_path,
            index=False,
        )

        logger.info(
            "KPI summary exported successfully."
        )

        return kpi_df

    # =========================================================
    # EXCEL DASHBOARD EXPORT
    # =========================================================
    def generate_excel_dashboard_export(
        self,
        weather_df: pd.DataFrame,
        alert_df: pd.DataFrame,
        forecast_df: pd.DataFrame,
        kpi_df: pd.DataFrame,
    ) -> None:
        """
        Generate consolidated Excel dashboard report.

        Args:
            weather_df (pd.DataFrame):
                Weather dataframe.

            alert_df (pd.DataFrame):
                Alert dataframe.

            forecast_df (pd.DataFrame):
                Forecast dataframe.

            kpi_df (pd.DataFrame):
                KPI dataframe.

        Returns:
            None
        """

        logger.info(
            "Generating Excel dashboard export..."
        )

        output_path = (
            f"{self.output_dir}/"
            f"weather_dashboard_export.xlsx"
        )

        with pd.ExcelWriter(
            output_path,
            engine="xlsxwriter",
        ) as writer:

            weather_df.to_excel(
                writer,
                sheet_name="Weather_Data",
                index=False,
            )

            alert_df.to_excel(
                writer,
                sheet_name="Alerts",
                index=False,
            )

            forecast_df.to_excel(
                writer,
                sheet_name="Forecast_Summary",
                index=False,
            )

            kpi_df.to_excel(
                writer,
                sheet_name="KPI_Summary",
                index=False,
            )

        logger.info(
            "Excel dashboard export generated successfully."
        )

    # =========================================================
    # REPORT SUMMARY LOGGING
    # =========================================================
    def log_report_summary(
        self,
    ) -> None:
        """
        Log generated report summary.

        Returns:
            None
        """

        logger.info(
            "========== REPORT SUMMARY =========="
        )

        generated_files = list(
            Path(self.output_dir).glob("*")
        )

        for file in generated_files:

            logger.info(
                "Generated Report: %s",
                file.name,
            )

        logger.info(
            "===================================="
        )

    # =========================================================
    # COMPLETE REPORT PIPELINE
    # =========================================================
    def run_pipeline(self) -> None:
        """
        Execute complete reporting pipeline.

        Returns:
            None
        """

        logger.info(
            "Starting report generation pipeline..."
        )

        weather_df = self.load_weather_data()

        alert_df = self.load_alert_data()

        weather_report = (
            self.generate_weather_report(
                weather_df
            )
        )

        alert_summary = (
            self.generate_alert_summary(
                alert_df
            )
        )

        forecast_report = (
            self.generate_daily_forecast_report(
                weather_df
            )
        )

        kpi_summary = (
            self.generate_kpi_summary(
                weather_df,
                alert_df,
            )
        )

        self.generate_excel_dashboard_export(
            weather_df=weather_report,
            alert_df=alert_summary,
            forecast_df=forecast_report,
            kpi_df=kpi_summary,
        )

        self.log_report_summary()

        logger.info(
            "Report generation pipeline completed successfully."
        )


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    report_generator = (
        WeatherReportGenerator()
    )

    report_generator.run_pipeline()

    print(
        "\nWeather Report Generation Completed.\n"
    )

    print(
        "Reports exported successfully to:"
    )

    print(
        "outputs/reports/"
    )
