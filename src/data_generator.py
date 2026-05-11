"""
Synthetic Weather Data Generator Module.

This module generates realistic synthetic weather datasets for the
Weather Forecast & Alert Application.

Purpose:
- Simulate real-world weather monitoring pipelines
- Remove dependency on external weather APIs
- Enable offline testing and demonstration
- Create controlled weather scenarios for alert generation
- Support forecast analytics and dashboard visualization

Generated Weather Metrics:
- Temperature
- Humidity
- Wind speed
- Rainfall
- Rain probability
- UV index
- Atmospheric pressure

Features:
- Multi-city simulation
- Configurable forecast duration
- Extreme weather simulation
- Realistic climate-based weather generation
- CSV export support
- Time-series generation
- Dynamic city loading from configuration

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import random
from datetime import datetime, timedelta
from typing import Dict, List

import numpy as np
import pandas as pd
from faker import Faker

from src.logger import get_logger
from src.utils import (
    ensure_directory,
    generate_random_float,
    save_dataframe_to_csv,
)

logger = get_logger(__name__)

fake = Faker()


class SyntheticWeatherGenerator:
    """
    Generate synthetic weather forecast datasets.
    """

    def __init__(
        self,
        output_path: str = "data/raw/synthetic_weather.csv",
        city_config_path: str = "config/cities_config.csv",
        forecast_hours: int = 72,
        seed: int = 42,
    ) -> None:
        """
        Initialize synthetic weather generator.

        Args:
            output_path (str):
                CSV output path.

            city_config_path (str):
                City configuration CSV path.

            forecast_hours (int):
                Number of forecast hours.

            seed (int):
                Random seed for reproducibility.
        """

        self.output_path = output_path
        self.city_config_path = city_config_path
        self.forecast_hours = forecast_hours

        random.seed(seed)
        np.random.seed(seed)

        self.city_dataframe = self.load_city_config()

        logger.info(
            "SyntheticWeatherGenerator initialized successfully."
        )

    # =========================================================
    # CITY CONFIGURATION LOADER
    # =========================================================
    def load_city_config(self) -> pd.DataFrame:
        """
        Load city configuration CSV.

        Returns:
            pd.DataFrame:
                City configuration dataframe.
        """

        try:
            city_df = pd.read_csv(self.city_config_path)

            logger.info(
                "City configuration loaded successfully."
            )

            logger.info(
                "Total configured cities: %d",
                len(city_df),
            )

            return city_df

        except FileNotFoundError as error:
            logger.exception(
                "City configuration file not found."
            )
            raise error

        except Exception as error:
            logger.exception(
                "Failed to load city configuration."
            )
            raise error

    # =========================================================
    # CLIMATE PROFILE GENERATOR
    # =========================================================
    def get_climate_profile(
        self,
        climate_type: str,
    ) -> Dict[str, float]:
        """
        Generate weather profile based on climate type.

        Climate-specific simulation improves realism by
        assigning unique temperature and humidity ranges
        to different geographical regions.

        Args:
            climate_type (str):
                Climate category.

        Returns:
            Dict[str, float]:
                Climate profile ranges.
        """

        climate_profiles = {
            "Tropical Wet-Dry": {
                "temp_min": 28,
                "temp_max": 41,
                "humidity_min": 65,
                "humidity_max": 95,
            },
            "Tropical Wet": {
                "temp_min": 27,
                "temp_max": 36,
                "humidity_min": 75,
                "humidity_max": 98,
            },
            "Semi-Arid": {
                "temp_min": 24,
                "temp_max": 45,
                "humidity_min": 35,
                "humidity_max": 75,
            },
            "Hot Semi-Arid": {
                "temp_min": 30,
                "temp_max": 46,
                "humidity_min": 20,
                "humidity_max": 55,
            },
            "Tropical Savanna": {
                "temp_min": 20,
                "temp_max": 32,
                "humidity_min": 50,
                "humidity_max": 82,
            },
            "Humid Subtropical": {
                "temp_min": 18,
                "temp_max": 38,
                "humidity_min": 55,
                "humidity_max": 90,
            },
        }

        default_profile = {
            "temp_min": 22,
            "temp_max": 38,
            "humidity_min": 45,
            "humidity_max": 85,
        }

        return climate_profiles.get(
            climate_type,
            default_profile,
        )

    # =========================================================
    # WEATHER SIMULATION HELPERS
    # =========================================================
    def generate_temperature(
        self,
        climate_profile: Dict[str, float],
    ) -> float:
        """
        Generate synthetic temperature.

        Args:
            climate_profile (Dict[str, float]):
                Climate profile.

        Returns:
            float:
                Simulated temperature.
        """

        return generate_random_float(
            climate_profile["temp_min"],
            climate_profile["temp_max"],
        )

    def generate_humidity(
        self,
        climate_profile: Dict[str, float],
    ) -> float:
        """
        Generate synthetic humidity.

        Args:
            climate_profile (Dict[str, float]):
                Climate profile.

        Returns:
            float:
                Simulated humidity percentage.
        """

        return generate_random_float(
            climate_profile["humidity_min"],
            climate_profile["humidity_max"],
        )

    def generate_rain_probability(self) -> float:
        """
        Generate rain probability.

        Returns:
            float:
                Rain probability percentage.
        """

        return generate_random_float(0, 100)

    def generate_rainfall_mm(
        self,
        rain_probability: float,
    ) -> float:
        """
        Generate rainfall amount based on rain probability.

        Args:
            rain_probability (float):
                Rain probability percentage.

        Returns:
            float:
                Rainfall in mm.
        """

        if rain_probability >= 70:
            return generate_random_float(20, 100)

        if rain_probability >= 40:
            return generate_random_float(5, 25)

        return generate_random_float(0, 5)

    def generate_wind_speed(self) -> float:
        """
        Generate wind speed.

        Returns:
            float:
                Wind speed in m/s.
        """

        return generate_random_float(1, 20)

    def generate_uv_index(self) -> float:
        """
        Generate UV index.

        Returns:
            float:
                UV index.
        """

        return generate_random_float(1, 12)

    def generate_pressure(self) -> float:
        """
        Generate atmospheric pressure.

        Returns:
            float:
                Pressure in hPa.
        """

        return generate_random_float(990, 1035)

    # =========================================================
    # EXTREME WEATHER CONDITIONS
    # =========================================================
    def inject_extreme_conditions(
        self,
        row: Dict,
    ) -> Dict:
        """
        Randomly inject extreme weather events.

        This simulates:
        - Heatwaves
        - Storms
        - Heavy rainfall
        - Humidity spikes

        Args:
            row (Dict):
                Weather row dictionary.

        Returns:
            Dict:
                Modified weather row.
        """

        extreme_event = random.choice(
            [
                "none",
                "heatwave",
                "storm",
                "heavy_rain",
                "humidity_spike",
            ]
        )

        if extreme_event == "heatwave":
            row["temperature_c"] = generate_random_float(
                42,
                47,
            )

        elif extreme_event == "storm":
            row["wind_speed_ms"] = generate_random_float(
                16,
                25,
            )

        elif extreme_event == "heavy_rain":
            row["rain_probability"] = generate_random_float(
                80,
                100,
            )
            row["rainfall_mm"] = generate_random_float(
                60,
                120,
            )

        elif extreme_event == "humidity_spike":
            row["humidity_percent"] = generate_random_float(
                90,
                100,
            )

        row["weather_event"] = extreme_event

        return row

    # =========================================================
    # MAIN DATASET GENERATION
    # =========================================================
    def generate_dataset(self) -> pd.DataFrame:
        """
        Generate complete synthetic weather dataset.

        Returns:
            pd.DataFrame:
                Synthetic weather dataframe.
        """

        logger.info(
            "Generating synthetic weather dataset..."
        )

        records: List[Dict] = []

        start_time = datetime.now()

        for _, city_row in self.city_dataframe.iterrows():

            city_name = city_row["city"]
            climate_type = city_row["climate_type"]

            climate_profile = self.get_climate_profile(
                climate_type
            )

            logger.info(
                "Generating weather for city: %s",
                city_name,
            )

            for hour in range(self.forecast_hours):

                timestamp = start_time + timedelta(
                    hours=hour
                )

                rain_probability = (
                    self.generate_rain_probability()
                )

                weather_row = {
                    "city": city_name,
                    "state": city_row["state"],
                    "country": city_row["country"],
                    "latitude": city_row["latitude"],
                    "longitude": city_row["longitude"],
                    "timezone": city_row["timezone"],
                    "climate_type": climate_type,
                    "timestamp": timestamp.strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    "temperature_c": self.generate_temperature(
                        climate_profile
                    ),
                    "humidity_percent": self.generate_humidity(
                        climate_profile
                    ),
                    "wind_speed_ms": self.generate_wind_speed(),
                    "rain_probability": rain_probability,
                    "rainfall_mm": self.generate_rainfall_mm(
                        rain_probability
                    ),
                    "uv_index": self.generate_uv_index(),
                    "pressure_hpa": self.generate_pressure(),
                }

                weather_row = (
                    self.inject_extreme_conditions(
                        weather_row
                    )
                )

                records.append(weather_row)

        dataframe = pd.DataFrame(records)

        logger.info(
            "Synthetic weather dataset generated successfully."
        )

        logger.info(
            "Total records generated: %d",
            len(dataframe),
        )

        return dataframe

    # =========================================================
    # EXPORT DATASET
    # =========================================================
    def export_dataset(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Export synthetic dataset to CSV.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        ensure_directory("data/raw")

        save_dataframe_to_csv(
            dataframe,
            self.output_path,
        )

        logger.info(
            "Synthetic dataset exported successfully."
        )

    # =========================================================
    # COMPLETE PIPELINE
    # =========================================================
    def run_pipeline(self) -> pd.DataFrame:
        """
        Execute complete synthetic weather pipeline.

        Returns:
            pd.DataFrame:
                Generated dataframe.
        """

        logger.info(
            "Starting synthetic weather generation pipeline."
        )

        dataframe = self.generate_dataset()

        self.export_dataset(dataframe)

        logger.info(
            "Weather generation pipeline completed successfully."
        )

        return dataframe


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    generator = SyntheticWeatherGenerator(
        forecast_hours=72,
    )

    weather_df = generator.run_pipeline()

    print("\nSynthetic Weather Dataset Preview:\n")

    print(weather_df.head())

    print("\nDataset Shape:", weather_df.shape)
