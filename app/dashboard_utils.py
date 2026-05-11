"""
Dashboard Utility Functions Module.

This module contains reusable helper functions for the
premium Power BI-style Streamlit dashboard used in the
Weather Forecast & Alert Application.

Responsibilities:
- Load weather datasets
- Load alert datasets
- KPI calculations
- Metric formatting
- Streamlit styling helpers
- Plotly chart generators
- City-level filtering
- Dashboard analytics preparation
- Executive summary generation

Dashboard Philosophy:
This dashboard is designed to mimic:
- Power BI dashboards
- Operations monitoring systems
- Smart-grid monitoring platforms
- Industrial analytics dashboards
- Enterprise weather intelligence systems

Design Goals:
- Professional UI
- Premium analytics feel
- Real-time monitoring appearance
- Executive-level KPI presentation
- Clean visual storytelling

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from typing import Dict, List, Tuple

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.database import WeatherDatabase
from src.logger import get_logger

logger = get_logger(__name__)


# =========================================================
# DATABASE CONNECTION
# =========================================================
database = WeatherDatabase()


# =========================================================
# DATA LOADING HELPERS
# =========================================================
def load_weather_data() -> pd.DataFrame:
    """
    Load weather data from SQLite database.

    Returns:
        pd.DataFrame:
            Weather dataframe.
    """

    logger.info(
        "Loading weather data for dashboard..."
    )

    dataframe = (
        database.fetch_weather_data()
    )

    if dataframe.empty:
        logger.warning(
            "No weather data available."
        )

        return dataframe

    dataframe["timestamp"] = pd.to_datetime(
        dataframe["timestamp"]
    )

    logger.info(
        "Weather data loaded successfully."
    )

    return dataframe


def load_alert_data() -> pd.DataFrame:
    """
    Load alert data from SQLite database.

    Returns:
        pd.DataFrame:
            Alert dataframe.
    """

    logger.info(
        "Loading alert data for dashboard..."
    )

    dataframe = (
        database.fetch_alert_logs()
    )

    logger.info(
        "Alert data loaded successfully."
    )

    return dataframe


# =========================================================
# KPI CALCULATIONS
# =========================================================
def calculate_kpis(
    weather_df: pd.DataFrame,
    alert_df: pd.DataFrame,
) -> Dict[str, float]:
    """
    Generate dashboard KPI metrics.

    Args:
        weather_df (pd.DataFrame):
            Weather dataframe.

        alert_df (pd.DataFrame):
            Alert dataframe.

    Returns:
        Dict[str, float]:
            KPI metrics dictionary.
    """

    logger.info(
        "Calculating dashboard KPIs..."
    )

    if weather_df.empty:

        return {
            "total_records": 0,
            "avg_temperature": 0,
            "avg_humidity": 0,
            "avg_wind_speed": 0,
            "total_alerts": 0,
            "cities_monitored": 0,
        }

    kpis = {
        "total_records": len(weather_df),
        "avg_temperature": round(
            weather_df[
                "temperature_c"
            ].mean(),
            2,
        ),
        "avg_humidity": round(
            weather_df[
                "humidity_percent"
            ].mean(),
            2,
        ),
        "avg_wind_speed": round(
            weather_df[
                "wind_speed_ms"
            ].mean(),
            2,
        ),
        "total_alerts": len(alert_df),
        "cities_monitored": weather_df[
            "city"
        ].nunique(),
    }

    logger.info(
        "Dashboard KPIs generated successfully."
    )

    return kpis


# =========================================================
# CITY FILTERING
# =========================================================
def filter_city_data(
    dataframe: pd.DataFrame,
    selected_city: str,
) -> pd.DataFrame:
    """
    Filter weather data by city.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

        selected_city (str):
            Selected city.

    Returns:
        pd.DataFrame:
            Filtered dataframe.
    """

    if selected_city == "All Cities":
        return dataframe

    filtered_df = dataframe[
        dataframe["city"]
        == selected_city
    ]

    logger.info(
        "Filtered dashboard data for city: %s",
        selected_city,
    )

    return filtered_df


# =========================================================
# TEMPERATURE TREND CHART
# =========================================================
def create_temperature_trend_chart(
    dataframe: pd.DataFrame,
) -> go.Figure:
    """
    Generate interactive temperature trend chart.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

    Returns:
        go.Figure:
            Plotly figure.
    """

    logger.info(
        "Creating temperature trend chart..."
    )

    figure = px.line(
        dataframe,
        x="timestamp",
        y="temperature_c",
        color="city",
        title="Temperature Forecast Trend",
        markers=True,
    )

    figure.update_layout(
        template="plotly_dark",
        height=500,
        title_x=0.02,
        xaxis_title="Timestamp",
        yaxis_title="Temperature (°C)",
        legend_title="City",
    )

    return figure


# =========================================================
# HUMIDITY ANALYSIS CHART
# =========================================================
def create_humidity_chart(
    dataframe: pd.DataFrame,
) -> go.Figure:
    """
    Generate humidity comparison chart.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

    Returns:
        go.Figure:
            Plotly figure.
    """

    logger.info(
        "Creating humidity analysis chart..."
    )

    grouped_df = (
        dataframe.groupby("city")[
            "humidity_percent"
        ]
        .mean()
        .reset_index()
    )

    figure = px.bar(
        grouped_df,
        x="city",
        y="humidity_percent",
        title="Average Humidity by City",
        text_auto=".2f",
    )

    figure.update_layout(
        template="plotly_dark",
        height=450,
        title_x=0.02,
        xaxis_title="City",
        yaxis_title="Humidity (%)",
    )

    return figure


# =========================================================
# WIND SPEED CHART
# =========================================================
def create_wind_speed_chart(
    dataframe: pd.DataFrame,
) -> go.Figure:
    """
    Generate wind-speed analysis chart.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

    Returns:
        go.Figure:
            Plotly figure.
    """

    logger.info(
        "Creating wind-speed chart..."
    )

    grouped_df = (
        dataframe.groupby("city")[
            "wind_speed_ms"
        ]
        .mean()
        .reset_index()
    )

    figure = px.area(
        grouped_df,
        x="city",
        y="wind_speed_ms",
        title="Average Wind Speed Analysis",
    )

    figure.update_layout(
        template="plotly_dark",
        height=450,
        title_x=0.02,
        xaxis_title="City",
        yaxis_title="Wind Speed (m/s)",
    )

    return figure


# =========================================================
# RAINFALL FORECAST CHART
# =========================================================
def create_rainfall_chart(
    dataframe: pd.DataFrame,
) -> go.Figure:
    """
    Generate rainfall forecast chart.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

    Returns:
        go.Figure:
            Plotly figure.
    """

    logger.info(
        "Creating rainfall forecast chart..."
    )

    grouped_df = (
        dataframe.groupby("city")[
            "rainfall_mm"
        ]
        .sum()
        .reset_index()
    )

    figure = px.bar(
        grouped_df,
        x="city",
        y="rainfall_mm",
        title="Total Rainfall Forecast",
        text_auto=".2f",
    )

    figure.update_layout(
        template="plotly_dark",
        height=450,
        title_x=0.02,
        xaxis_title="City",
        yaxis_title="Rainfall (mm)",
    )

    return figure


# =========================================================
# ALERT DISTRIBUTION CHART
# =========================================================
def create_alert_distribution_chart(
    alert_df: pd.DataFrame,
) -> go.Figure:
    """
    Generate alert distribution pie chart.

    Args:
        alert_df (pd.DataFrame):
            Alert dataframe.

    Returns:
        go.Figure:
            Plotly figure.
    """

    logger.info(
        "Creating alert distribution chart..."
    )

    if alert_df.empty:

        figure = go.Figure()

        figure.update_layout(
            title="No Alerts Available"
        )

        return figure

    grouped_df = (
        alert_df["alert_type"]
        .value_counts()
        .reset_index()
    )

    grouped_df.columns = [
        "alert_type",
        "count",
    ]

    figure = px.pie(
        grouped_df,
        names="alert_type",
        values="count",
        title="Weather Alert Distribution",
    )

    figure.update_layout(
        template="plotly_dark",
        height=450,
        title_x=0.02,
    )

    return figure


# =========================================================
# EXECUTIVE SUMMARY
# =========================================================
def generate_executive_summary(
    weather_df: pd.DataFrame,
    alert_df: pd.DataFrame,
) -> str:
    """
    Generate dashboard executive summary.

    Args:
        weather_df (pd.DataFrame):
            Weather dataframe.

        alert_df (pd.DataFrame):
            Alert dataframe.

    Returns:
        str:
            Executive summary text.
    """

    if weather_df.empty:

        return (
            "No weather data available for analysis."
        )

    hottest_city = (
        weather_df.groupby("city")[
            "temperature_c"
        ]
        .mean()
        .idxmax()
    )

    wettest_city = (
        weather_df.groupby("city")[
            "rainfall_mm"
        ]
        .sum()
        .idxmax()
    )

    highest_alert_city = "N/A"

    if not alert_df.empty:

        highest_alert_city = (
            alert_df["city"]
            .value_counts()
            .idxmax()
        )

    summary = (
        f"""
        • Highest average temperature observed in:
        {hottest_city}

        • Highest rainfall forecast detected in:
        {wettest_city}

        • Most weather alerts generated for:
        {highest_alert_city}

        • Total monitored cities:
        {weather_df['city'].nunique()}

        • Total generated alerts:
        {len(alert_df)}
        """
    )

    logger.info(
        "Executive summary generated successfully."
    )

    return summary


# =========================================================
# CITY LIST HELPER
# =========================================================
def get_available_cities(
    dataframe: pd.DataFrame,
) -> List[str]:
    """
    Get available city list for dashboard.

    Args:
        dataframe (pd.DataFrame):
            Weather dataframe.

    Returns:
        List[str]:
            Available cities.
    """

    if dataframe.empty:
        return ["All Cities"]

    cities = sorted(
        dataframe["city"]
        .dropna()
        .unique()
        .tolist()
    )

    return ["All Cities"] + cities


# =========================================================
# METRIC FORMATTERS
# =========================================================
def format_temperature(
    value: float,
) -> str:
    """
    Format temperature value.

    Args:
        value (float):
            Temperature value.

    Returns:
        str:
            Formatted temperature.
    """

    return f"{value:.2f} °C"


def format_humidity(
    value: float,
) -> str:
    """
    Format humidity value.

    Args:
        value (float):
            Humidity value.

    Returns:
        str:
            Formatted humidity.
    """

    return f"{value:.2f} %"


def format_wind_speed(
    value: float,
) -> str:
    """
    Format wind-speed value.

    Args:
        value (float):
            Wind speed value.

    Returns:
        str:
            Formatted wind speed.
    """

    return f"{value:.2f} m/s"
