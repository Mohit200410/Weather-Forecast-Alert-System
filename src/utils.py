"""
Utility Helper Functions Module.

This module contains reusable utility/helper functions used across the
Weather Forecast & Alert Application.

Responsibilities:
- File and directory handling
- YAML configuration loading
- Timestamp formatting
- Data validation
- Unit conversions
- Safe CSV operations
- Generic helper utilities
- Weather severity categorization

This module acts as a shared utility layer across:
- Data generation
- Analytics
- Alert engine
- Dashboard
- API services
- Reporting pipeline

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import os
import random
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd
import yaml

from src.logger import get_logger

logger = get_logger(__name__)


# =========================================================
# DIRECTORY & FILE HELPERS
# =========================================================
def ensure_directory(path: str) -> None:
    """
    Create directory if it does not exist.

    Args:
        path (str):
            Directory path.

    Returns:
        None
    """

    try:
        Path(path).mkdir(parents=True, exist_ok=True)
        logger.info("Directory ensured: %s", path)

    except Exception as error:
        logger.exception("Failed to create directory: %s", path)
        raise error


def file_exists(file_path: str) -> bool:
    """
    Check whether a file exists.

    Args:
        file_path (str):
            File path.

    Returns:
        bool:
            True if file exists else False.
    """

    exists = Path(file_path).is_file()

    logger.debug("File exists check: %s -> %s", file_path, exists)

    return exists


# =========================================================
# YAML CONFIGURATION
# =========================================================
def load_yaml_config(config_path: str) -> Dict[str, Any]:
    """
    Load YAML configuration file.

    Args:
        config_path (str):
            Path to YAML config file.

    Returns:
        Dict[str, Any]:
            Parsed configuration dictionary.
    """

    try:
        with open(config_path, "r", encoding="utf-8") as yaml_file:
            config_data = yaml.safe_load(yaml_file)

        logger.info("Configuration loaded successfully.")

        return config_data

    except FileNotFoundError:
        logger.error("Config file not found: %s", config_path)
        raise

    except yaml.YAMLError as error:
        logger.exception("Invalid YAML format.")
        raise error


# =========================================================
# DATETIME HELPERS
# =========================================================
def get_current_timestamp() -> str:
    """
    Generate formatted timestamp.

    Returns:
        str:
            Current timestamp in ISO format.
    """

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def generate_hourly_timestamps(
    hours: int = 24,
) -> List[str]:
    """
    Generate hourly timestamps.

    Args:
        hours (int):
            Number of hourly timestamps.

    Returns:
        List[str]:
            List of timestamps.
    """

    timestamps = []

    current_time = datetime.now()

    for hour in range(hours):
        timestamp = current_time.replace(
            minute=0,
            second=0,
            microsecond=0,
        )

        timestamps.append(timestamp.strftime("%Y-%m-%d %H:%M:%S"))

        current_time = current_time.replace(
            hour=(current_time.hour + 1) % 24
        )

    logger.info("Generated %d hourly timestamps.", hours)

    return timestamps


# =========================================================
# DATA VALIDATION
# =========================================================
def validate_weather_value(
    value: float,
    min_value: float,
    max_value: float,
) -> bool:
    """
    Validate weather metric value.

    Args:
        value (float):
            Input weather value.

        min_value (float):
            Minimum allowed value.

        max_value (float):
            Maximum allowed value.

    Returns:
        bool:
            Validation status.
    """

    return min_value <= value <= max_value


def validate_dataframe(
    dataframe: pd.DataFrame,
    required_columns: List[str],
) -> bool:
    """
    Validate required DataFrame columns.

    Args:
        dataframe (pd.DataFrame):
            Input dataframe.

        required_columns (List[str]):
            Required columns list.

    Returns:
        bool:
            Validation result.
    """

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        logger.error(
            "Missing required columns: %s",
            missing_columns,
        )
        return False

    logger.info("DataFrame validation successful.")

    return True


# =========================================================
# WEATHER HELPERS
# =========================================================
def classify_temperature_risk(
    temperature_c: float,
) -> str:
    """
    Classify temperature severity level.

    Args:
        temperature_c (float):
            Temperature in Celsius.

    Returns:
        str:
            Severity category.
    """

    if temperature_c >= 42:
        return "Extreme Heat"

    if temperature_c >= 35:
        return "High Temperature"

    if temperature_c <= 10:
        return "Cold Weather"

    return "Normal"


def classify_rain_risk(
    rain_probability: float,
) -> str:
    """
    Categorize rain severity.

    Args:
        rain_probability (float):
            Rain probability percentage.

    Returns:
        str:
            Rain severity category.
    """

    if rain_probability >= 85:
        return "Heavy Rain"

    if rain_probability >= 60:
        return "Rain Expected"

    return "Low Rain Risk"


def convert_ms_to_kmh(
    wind_speed_ms: float,
) -> float:
    """
    Convert wind speed from m/s to km/h.

    Args:
        wind_speed_ms (float):
            Wind speed in meters/second.

    Returns:
        float:
            Wind speed in km/h.
    """

    return round(wind_speed_ms * 3.6, 2)


# =========================================================
# CSV HELPERS
# =========================================================
def save_dataframe_to_csv(
    dataframe: pd.DataFrame,
    output_path: str,
) -> None:
    """
    Save dataframe to CSV safely.

    Args:
        dataframe (pd.DataFrame):
            DataFrame to save.

        output_path (str):
            Output CSV path.

    Returns:
        None
    """

    try:
        output_directory = os.path.dirname(output_path)

        if output_directory:
            ensure_directory(output_directory)

        dataframe.to_csv(output_path, index=False)

        logger.info(
            "CSV saved successfully: %s",
            output_path,
        )

    except Exception as error:
        logger.exception(
            "Failed to save CSV file."
        )
        raise error


def load_csv_data(
    file_path: str,
) -> pd.DataFrame:
    """
    Load CSV file into DataFrame.

    Args:
        file_path (str):
            CSV file path.

    Returns:
        pd.DataFrame:
            Loaded dataframe.
    """

    try:
        dataframe = pd.read_csv(file_path)

        logger.info(
            "CSV loaded successfully: %s",
            file_path,
        )

        return dataframe

    except FileNotFoundError:
        logger.error(
            "CSV file not found: %s",
            file_path,
        )
        raise

    except Exception as error:
        logger.exception(
            "Error loading CSV file."
        )
        raise error


# =========================================================
# RANDOMIZATION HELPERS
# =========================================================
def generate_random_float(
    min_value: float,
    max_value: float,
    precision: int = 2,
) -> float:
    """
    Generate random float value.

    Args:
        min_value (float):
            Minimum value.

        max_value (float):
            Maximum value.

        precision (int):
            Decimal precision.

    Returns:
        float:
            Random float.
    """

    return round(
        random.uniform(min_value, max_value),
        precision,
    )


# =========================================================
# MAIN TEST BLOCK
# =========================================================
if __name__ == "__main__":
    logger.info("Testing utility module.")

    sample_temp = 41.5
    risk = classify_temperature_risk(sample_temp)

    logger.info(
        "Temperature %.2f°C classified as: %s",
        sample_temp,
        risk,
    )

    timestamps = generate_hourly_timestamps(5)

    logger.info("Generated timestamps: %s", timestamps)
