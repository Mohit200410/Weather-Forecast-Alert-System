"""
Weather Alert Engine Module.

This module evaluates processed weather forecasts and generates
rule-based operational alerts for the
Weather Forecast & Alert Application.

Responsibilities:
- Heatwave detection
- Rain alert detection
- Wind/storm alert detection
- Humidity alert detection
- UV risk evaluation
- Alert severity classification
- Alert logging
- Alert persistence in SQLite
- Dashboard/API-ready alert generation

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
Dashboard + FastAPI + Reports

Alert Categories:
- Heat Alert
- Rain Alert
- Wind Alert
- Humidity Alert
- UV Alert

System Benefits:
- Automated monitoring
- Operational risk awareness
- Smart weather notifications
- Forecast-driven decision support
- Environmental condition tracking

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from typing import Dict, List

import pandas as pd

from src.database import WeatherDatabase
from src.logger import get_logger

logger = get_logger(__name__)


class WeatherAlertEngine:
    """
    Rule-based weather alert engine.
    """

    def __init__(self) -> None:
        """
        Initialize alert engine.
        """

        self.database = WeatherDatabase()

        # ==========================================
        # ALERT THRESHOLDS
        # ==========================================
        self.temperature_threshold = 40
        self.wind_speed_threshold = 15
        self.humidity_threshold = 90
        self.rain_probability_threshold = 70
        self.uv_index_threshold = 8

        logger.info(
            "WeatherAlertEngine initialized successfully."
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
            "Loading weather data for alert evaluation..."
        )

        dataframe = (
            self.database.fetch_weather_data()
        )

        if dataframe.empty:
            raise ValueError(
                "No weather data available for alert generation."
            )

        logger.info(
            "Weather data loaded successfully."
        )

        return dataframe

    # =========================================================
    # SEVERITY CLASSIFICATION
    # =========================================================
    def classify_severity(
        self,
        metric_value: float,
        warning_threshold: float,
        critical_threshold: float,
    ) -> str:
        """
        Classify alert severity.

        Args:
            metric_value (float):
                Current weather metric.

            warning_threshold (float):
                Warning-level threshold.

            critical_threshold (float):
                Critical-level threshold.

        Returns:
            str:
                Severity level.
        """

        if metric_value >= critical_threshold:
            return "Critical"

        if metric_value >= warning_threshold:
            return "Warning"

        return "Normal"

    # =========================================================
    # HEAT ALERT DETECTION
    # =========================================================
    def detect_heat_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> List[Dict]:
        """
        Detect heatwave alerts.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            List[Dict]:
                Heat alert records.
        """

        logger.info(
            "Evaluating heat alerts..."
        )

        alerts = []

        heat_df = dataframe[
            dataframe["temperature_c"]
            >= self.temperature_threshold
        ]

        for _, row in heat_df.iterrows():

            severity = self.classify_severity(
                metric_value=row["temperature_c"],
                warning_threshold=40,
                critical_threshold=44,
            )

            alert = {
                "city": row["city"],
                "alert_type": "Heat Alert",
                "alert_message": (
                    f"High temperature detected "
                    f"({row['temperature_c']}°C)"
                ),
                "severity": severity,
                "timestamp": row["timestamp"],
            }

            alerts.append(alert)

        logger.info(
            "Heat alerts detected: %d",
            len(alerts),
        )

        return alerts

    # =========================================================
    # RAIN ALERT DETECTION
    # =========================================================
    def detect_rain_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> List[Dict]:
        """
        Detect rainfall alerts.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            List[Dict]:
                Rain alert records.
        """

        logger.info(
            "Evaluating rain alerts..."
        )

        alerts = []

        rain_df = dataframe[
            dataframe["rain_probability"]
            >= self.rain_probability_threshold
        ]

        for _, row in rain_df.iterrows():

            severity = self.classify_severity(
                metric_value=row["rain_probability"],
                warning_threshold=70,
                critical_threshold=90,
            )

            alert = {
                "city": row["city"],
                "alert_type": "Rain Alert",
                "alert_message": (
                    f"Heavy rainfall probability detected "
                    f"({row['rain_probability']}%)"
                ),
                "severity": severity,
                "timestamp": row["timestamp"],
            }

            alerts.append(alert)

        logger.info(
            "Rain alerts detected: %d",
            len(alerts),
        )

        return alerts

    # =========================================================
    # WIND ALERT DETECTION
    # =========================================================
    def detect_wind_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> List[Dict]:
        """
        Detect wind/storm alerts.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            List[Dict]:
                Wind alert records.
        """

        logger.info(
            "Evaluating wind alerts..."
        )

        alerts = []

        wind_df = dataframe[
            dataframe["wind_speed_ms"]
            >= self.wind_speed_threshold
        ]

        for _, row in wind_df.iterrows():

            severity = self.classify_severity(
                metric_value=row["wind_speed_ms"],
                warning_threshold=15,
                critical_threshold=20,
            )

            alert = {
                "city": row["city"],
                "alert_type": "Wind Alert",
                "alert_message": (
                    f"High wind speed detected "
                    f"({row['wind_speed_ms']} m/s)"
                ),
                "severity": severity,
                "timestamp": row["timestamp"],
            }

            alerts.append(alert)

        logger.info(
            "Wind alerts detected: %d",
            len(alerts),
        )

        return alerts

    # =========================================================
    # HUMIDITY ALERT DETECTION
    # =========================================================
    def detect_humidity_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> List[Dict]:
        """
        Detect humidity alerts.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            List[Dict]:
                Humidity alert records.
        """

        logger.info(
            "Evaluating humidity alerts..."
        )

        alerts = []

        humidity_df = dataframe[
            dataframe["humidity_percent"]
            >= self.humidity_threshold
        ]

        for _, row in humidity_df.iterrows():

            severity = self.classify_severity(
                metric_value=row["humidity_percent"],
                warning_threshold=90,
                critical_threshold=96,
            )

            alert = {
                "city": row["city"],
                "alert_type": "Humidity Alert",
                "alert_message": (
                    f"High humidity detected "
                    f"({row['humidity_percent']}%)"
                ),
                "severity": severity,
                "timestamp": row["timestamp"],
            }

            alerts.append(alert)

        logger.info(
            "Humidity alerts detected: %d",
            len(alerts),
        )

        return alerts

    # =========================================================
    # UV ALERT DETECTION
    # =========================================================
    def detect_uv_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> List[Dict]:
        """
        Detect UV risk alerts.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            List[Dict]:
                UV alert records.
        """

        logger.info(
            "Evaluating UV alerts..."
        )

        alerts = []

        uv_df = dataframe[
            dataframe["uv_index"]
            >= self.uv_index_threshold
        ]

        for _, row in uv_df.iterrows():

            severity = self.classify_severity(
                metric_value=row["uv_index"],
                warning_threshold=8,
                critical_threshold=11,
            )

            alert = {
                "city": row["city"],
                "alert_type": "UV Alert",
                "alert_message": (
                    f"High UV index detected "
                    f"({row['uv_index']})"
                ),
                "severity": severity,
                "timestamp": row["timestamp"],
            }

            alerts.append(alert)

        logger.info(
            "UV alerts detected: %d",
            len(alerts),
        )

        return alerts

    # =========================================================
    # SAVE ALERTS
    # =========================================================
    def save_alerts(
        self,
        alerts: List[Dict],
    ) -> None:
        """
        Save alerts into database.

        Args:
            alerts (List[Dict]):
                Alert records.

        Returns:
            None
        """

        logger.info(
            "Saving generated alerts..."
        )

        for alert in alerts:

            self.database.insert_alert(
                city=alert["city"],
                alert_type=alert["alert_type"],
                alert_message=alert["alert_message"],
                severity=alert["severity"],
                timestamp=alert["timestamp"],
            )

        logger.info(
            "Alerts saved successfully."
        )

    # =========================================================
    # GENERATE ALL ALERTS
    # =========================================================
    def generate_all_alerts(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Generate all alert categories.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            pd.DataFrame:
                Combined alerts dataframe.
        """

        logger.info(
            "Generating all weather alerts..."
        )

        all_alerts = []

        all_alerts.extend(
            self.detect_heat_alerts(
                dataframe
            )
        )

        all_alerts.extend(
            self.detect_rain_alerts(
                dataframe
            )
        )

        all_alerts.extend(
            self.detect_wind_alerts(
                dataframe
            )
        )

        all_alerts.extend(
            self.detect_humidity_alerts(
                dataframe
            )
        )

        all_alerts.extend(
            self.detect_uv_alerts(
                dataframe
            )
        )

        alerts_df = pd.DataFrame(
            all_alerts
        )

        logger.info(
            "Total alerts generated: %d",
            len(alerts_df),
        )

        return alerts_df

    # =========================================================
    # ALERT SUMMARY LOGGING
    # =========================================================
    def log_alert_summary(
        self,
        alerts_df: pd.DataFrame,
    ) -> None:
        """
        Log alert summary metrics.

        Args:
            alerts_df (pd.DataFrame):
                Alerts dataframe.

        Returns:
            None
        """

        if alerts_df.empty:

            logger.warning(
                "No alerts generated."
            )

            return

        logger.info(
            "========== ALERT SUMMARY =========="
        )

        alert_counts = (
            alerts_df["alert_type"]
            .value_counts()
            .to_dict()
        )

        severity_counts = (
            alerts_df["severity"]
            .value_counts()
            .to_dict()
        )

        logger.info(
            "Alert Distribution: %s",
            alert_counts,
        )

        logger.info(
            "Severity Distribution: %s",
            severity_counts,
        )

        logger.info(
            "==================================="
        )

    # =========================================================
    # COMPLETE ALERT PIPELINE
    # =========================================================
    def run_pipeline(self) -> pd.DataFrame:
        """
        Execute complete alert generation pipeline.

        Returns:
            pd.DataFrame:
                Generated alerts dataframe.
        """

        logger.info(
            "Starting alert engine pipeline..."
        )

        weather_df = self.load_weather_data()

        alerts_df = self.generate_all_alerts(
            weather_df
        )

        if not alerts_df.empty:

            self.save_alerts(
                alerts_df.to_dict(
                    orient="records"
                )
            )

        self.log_alert_summary(
            alerts_df
        )

        logger.info(
            "Alert engine pipeline completed successfully."
        )

        return alerts_df


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    alert_engine = (
        WeatherAlertEngine()
    )

    generated_alerts = (
        alert_engine.run_pipeline()
    )

    print(
        "\nWeather Alert Engine Completed.\n"
    )

    print(
        "Generated Alerts:\n"
    )

    print(
        generated_alerts.head()
    )

    print(
        "\nTotal Alerts:",
        len(generated_alerts),
    )
