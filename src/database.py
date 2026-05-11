"""
Database Management Module.

This module handles all SQLite database operations for the
Weather Forecast & Alert Application.

Responsibilities:
- SQLite database initialization
- Table creation
- Data insertion
- Data retrieval
- Query execution
- Database connection management
- Weather dataset persistence
- Alert log storage

Database Tables:
- weather_data
- alert_logs

System Benefits:
- Lightweight local storage
- Fast querying for dashboard analytics
- Historical weather tracking
- Alert persistence
- Forecast trend analysis

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import sqlite3
from typing import Optional

import pandas as pd

from src.logger import get_logger
from src.utils import ensure_directory

logger = get_logger(__name__)


class WeatherDatabase:
    """
    SQLite database manager for the weather application.
    """

    def __init__(
        self,
        db_path: str = "db/weather_alerts.db",
    ) -> None:
        """
        Initialize database manager.

        Args:
            db_path (str):
                SQLite database path.
        """

        self.db_path = db_path

        ensure_directory("db")

        self.initialize_database()

        logger.info(
            "WeatherDatabase initialized successfully."
        )

    # =========================================================
    # DATABASE CONNECTION
    # =========================================================
    def connect(self) -> sqlite3.Connection:
        """
        Create SQLite database connection.

        Returns:
            sqlite3.Connection:
                SQLite connection object.
        """

        try:

            connection = sqlite3.connect(
                self.db_path
            )

            logger.info(
                "Database connection established."
            )

            return connection

        except sqlite3.Error as error:

            logger.exception(
                "Failed to connect to database."
            )

            raise error

    # =========================================================
    # DATABASE INITIALIZATION
    # =========================================================
    def initialize_database(self) -> None:
        """
        Create required database tables.

        Returns:
            None
        """

        logger.info(
            "Initializing database tables..."
        )

        connection = self.connect()

        cursor = connection.cursor()

        try:

            # ==========================================
            # WEATHER DATA TABLE
            # ==========================================
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS weather_data (

                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    city TEXT NOT NULL,
                    state TEXT,
                    country TEXT,

                    latitude REAL,
                    longitude REAL,

                    timezone TEXT,
                    climate_type TEXT,

                    timestamp TEXT NOT NULL,

                    temperature_c REAL,
                    feels_like_c REAL,
                    humidity_percent REAL,

                    wind_speed_ms REAL,
                    rain_probability REAL,
                    rainfall_mm REAL,

                    uv_index REAL,
                    pressure_hpa REAL,
                    visibility_km REAL,

                    weather_condition TEXT,
                    weather_event TEXT,

                    heat_risk INTEGER,
                    rain_risk INTEGER,
                    wind_risk INTEGER,
                    humidity_risk INTEGER,

                    day_period TEXT,
                    weather_severity TEXT
                )
                """
            )

            # ==========================================
            # ALERT LOG TABLE
            # ==========================================
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS alert_logs (

                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    city TEXT NOT NULL,

                    alert_type TEXT NOT NULL,

                    alert_message TEXT NOT NULL,

                    severity TEXT NOT NULL,

                    timestamp TEXT NOT NULL
                )
                """
            )

            connection.commit()

            logger.info(
                "Database tables created successfully."
            )

        except sqlite3.Error as error:

            logger.exception(
                "Failed to initialize database tables."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # WEATHER DATA INSERTION
    # =========================================================
    def insert_weather_dataframe(
        self,
        dataframe: pd.DataFrame,
    ) -> None:
        """
        Insert weather dataframe into SQLite database.

        Args:
            dataframe (pd.DataFrame):
                Weather dataframe.

        Returns:
            None
        """

        logger.info(
            "Inserting weather dataframe into database..."
        )

        connection = self.connect()

        try:

            dataframe.to_sql(
                "weather_data",
                connection,
                if_exists="append",
                index=False,
            )

            logger.info(
                "Weather dataframe inserted successfully."
            )

            logger.info(
                "Inserted records: %d",
                len(dataframe),
            )

        except Exception as error:

            logger.exception(
                "Failed to insert weather dataframe."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # ALERT INSERTION
    # =========================================================
    def insert_alert(
        self,
        city: str,
        alert_type: str,
        alert_message: str,
        severity: str,
        timestamp: str,
    ) -> None:
        """
        Insert alert record into database.

        Args:
            city (str):
                City name.

            alert_type (str):
                Alert category.

            alert_message (str):
                Alert description.

            severity (str):
                Alert severity level.

            timestamp (str):
                Alert timestamp.

        Returns:
            None
        """

        logger.info(
            "Inserting alert for city: %s",
            city,
        )

        connection = self.connect()

        cursor = connection.cursor()

        try:

            cursor.execute(
                """
                INSERT INTO alert_logs (

                    city,
                    alert_type,
                    alert_message,
                    severity,
                    timestamp

                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    city,
                    alert_type,
                    alert_message,
                    severity,
                    timestamp,
                ),
            )

            connection.commit()

            logger.info(
                "Alert inserted successfully."
            )

        except sqlite3.Error as error:

            logger.exception(
                "Failed to insert alert."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # DATA RETRIEVAL
    # =========================================================
    def fetch_weather_data(
        self,
        city: Optional[str] = None,
    ) -> pd.DataFrame:
        """
        Retrieve weather data from database.

        Args:
            city (Optional[str]):
                City filter.

        Returns:
            pd.DataFrame:
                Weather dataframe.
        """

        connection = self.connect()

        try:

            query = """
            SELECT *
            FROM weather_data
            """

            parameters = ()

            if city:

                query += """
                WHERE city = ?
                """

                parameters = (city,)

            dataframe = pd.read_sql_query(
                query,
                connection,
                params=parameters,
            )

            logger.info(
                "Weather data retrieved successfully."
            )

            logger.info(
                "Retrieved records: %d",
                len(dataframe),
            )

            return dataframe

        except Exception as error:

            logger.exception(
                "Failed to fetch weather data."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # ALERT RETRIEVAL
    # =========================================================
    def fetch_alert_logs(self) -> pd.DataFrame:
        """
        Retrieve alert logs.

        Returns:
            pd.DataFrame:
                Alert logs dataframe.
        """

        connection = self.connect()

        try:

            dataframe = pd.read_sql_query(
                """
                SELECT *
                FROM alert_logs
                ORDER BY timestamp DESC
                """,
                connection,
            )

            logger.info(
                "Alert logs retrieved successfully."
            )

            logger.info(
                "Retrieved alerts: %d",
                len(dataframe),
            )

            return dataframe

        except Exception as error:

            logger.exception(
                "Failed to fetch alert logs."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # DATABASE CLEANUP
    # =========================================================
    def clear_weather_table(self) -> None:
        """
        Remove all weather records.

        Returns:
            None
        """

        logger.warning(
            "Clearing weather_data table..."
        )

        connection = self.connect()

        cursor = connection.cursor()

        try:

            cursor.execute(
                "DELETE FROM weather_data"
            )

            connection.commit()

            logger.info(
                "weather_data table cleared successfully."
            )

        except sqlite3.Error as error:

            logger.exception(
                "Failed to clear weather_data table."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # ALERT TABLE CLEANUP
    # =========================================================
    def clear_alert_table(self) -> None:
        """
        Remove all alert records.

        Returns:
            None
        """

        logger.warning(
            "Clearing alert_logs table..."
        )

        connection = self.connect()

        cursor = connection.cursor()

        try:

            cursor.execute(
                "DELETE FROM alert_logs"
            )

            connection.commit()

            logger.info(
                "alert_logs table cleared successfully."
            )

        except sqlite3.Error as error:

            logger.exception(
                "Failed to clear alert_logs table."
            )

            raise error

        finally:

            connection.close()

    # =========================================================
    # DATABASE METRICS
    # =========================================================
    def get_record_count(
        self,
        table_name: str,
    ) -> int:
        """
        Get total record count from table.

        Args:
            table_name (str):
                Table name.

        Returns:
            int:
                Record count.
        """

        connection = self.connect()

        cursor = connection.cursor()

        try:

            cursor.execute(
                f"SELECT COUNT(*) FROM {table_name}"
            )

            count = cursor.fetchone()[0]

            logger.info(
                "Table '%s' contains %d records.",
                table_name,
                count,
            )

            return count

        except sqlite3.Error as error:

            logger.exception(
                "Failed to retrieve record count."
            )

            raise error

        finally:

            connection.close()


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    db = WeatherDatabase()

    print(
        "\nDatabase initialized successfully."
    )

    weather_count = db.get_record_count(
        "weather_data"
    )

    alert_count = db.get_record_count(
        "alert_logs"
    )

    print(
        f"Weather Records: {weather_count}"
    )

    print(
        f"Alert Records: {alert_count}"
    )
