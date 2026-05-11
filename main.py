"""
Weather Forecast & Alert Application
Main End-to-End Pipeline Runner.

This script acts as the primary orchestration layer
for the complete Weather Forecast & Alert Application.

Responsibilities:
- Execute full weather pipeline
- Generate synthetic weather data
- Preprocess weather datasets
- Ingest cleaned data into SQLite
- Run analytics engine
- Generate operational alerts
- Create visualizations
- Export reports
- Provide centralized execution flow

Complete Pipeline:
Synthetic Weather Generation
        ↓
Data Preprocessing
        ↓
Database Ingestion
        ↓
Forecast Analytics
        ↓
Alert Engine
        ↓
Visualization Engine
        ↓
Report Generation

Generated Outputs:
- Synthetic datasets
- Cleaned datasets
- SQLite weather database
- Alert logs
- Forecast analytics
- Operational reports
- Dashboard charts

Execution Modes:
1. Full Pipeline Execution
2. Step-by-Step Debug Execution
3. Manual Module Execution
4. Scheduler-Compatible Execution

System Benefits:
- Single-entry execution point
- Unified orchestration layer
- Easier debugging and monitoring
- Production-style workflow management

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

from datetime import datetime

from src.alert_engine import (
    WeatherAlertEngine,
)
from src.analyze import (
    WeatherAnalyticsEngine,
)
from src.data_generator import (
    SyntheticWeatherGenerator,
)
from src.ingest import (
    WeatherDataIngestion,
)
from src.logger import get_logger
from src.preprocess import (
    WeatherDataPreprocessor,
)
from src.report_generator import (
    WeatherReportGenerator,
)
from src.visualize import (
    WeatherVisualizer,
)

logger = get_logger(__name__)


class WeatherForecastPipeline:
    """
    Main orchestration class for the
    Weather Forecast & Alert Application.
    """

    def __init__(self) -> None:
        """
        Initialize complete pipeline.
        """

        logger.info(
            "WeatherForecastPipeline initialized successfully."
        )

    # =========================================================
    # STEP 1 — SYNTHETIC WEATHER GENERATION
    # =========================================================
    def run_data_generation(self):
        """
        Generate synthetic weather dataset.

        Returns:
            pd.DataFrame:
                Generated weather dataframe.
        """

        logger.info(
            "STEP 1 — Starting synthetic weather generation..."
        )

        generator = (
            SyntheticWeatherGenerator(
                forecast_hours=72
            )
        )

        generated_df = (
            generator.run_pipeline()
        )

        logger.info(
            "Synthetic weather generation completed."
        )

        logger.info(
            "Generated records: %d",
            len(generated_df),
        )

        return generated_df

    # =========================================================
    # STEP 2 — DATA PREPROCESSING
    # =========================================================
    def run_preprocessing(self):
        """
        Execute preprocessing pipeline.

        Returns:
            pd.DataFrame:
                Cleaned dataframe.
        """

        logger.info(
            "STEP 2 — Starting preprocessing pipeline..."
        )

        preprocessor = (
            WeatherDataPreprocessor()
        )

        cleaned_df = (
            preprocessor.run_pipeline()
        )

        logger.info(
            "Preprocessing pipeline completed."
        )

        logger.info(
            "Cleaned records: %d",
            len(cleaned_df),
        )

        return cleaned_df

    # =========================================================
    # STEP 3 — DATABASE INGESTION
    # =========================================================
    def run_ingestion(self):
        """
        Execute database ingestion pipeline.

        Returns:
            pd.DataFrame:
                Ingested dataframe.
        """

        logger.info(
            "STEP 3 — Starting database ingestion..."
        )

        ingestion_pipeline = (
            WeatherDataIngestion()
        )

        ingested_df = (
            ingestion_pipeline.run_pipeline()
        )

        logger.info(
            "Database ingestion completed."
        )

        logger.info(
            "Ingested records: %d",
            len(ingested_df),
        )

        return ingested_df

    # =========================================================
    # STEP 4 — FORECAST ANALYTICS
    # =========================================================
    def run_analytics(self):
        """
        Execute analytics pipeline.

        Returns:
            dict:
                Analytics outputs.
        """

        logger.info(
            "STEP 4 — Starting analytics pipeline..."
        )

        analytics_engine = (
            WeatherAnalyticsEngine()
        )

        analytics_outputs = (
            analytics_engine.run_pipeline()
        )

        logger.info(
            "Analytics pipeline completed."
        )

        return analytics_outputs

    # =========================================================
    # STEP 5 — ALERT ENGINE
    # =========================================================
    def run_alert_engine(self):
        """
        Execute alert engine.

        Returns:
            pd.DataFrame:
                Generated alerts dataframe.
        """

        logger.info(
            "STEP 5 — Starting alert engine..."
        )

        alert_engine = (
            WeatherAlertEngine()
        )

        alerts_df = (
            alert_engine.run_pipeline()
        )

        logger.info(
            "Alert engine completed."
        )

        logger.info(
            "Generated alerts: %d",
            len(alerts_df),
        )

        return alerts_df

    # =========================================================
    # STEP 6 — VISUALIZATION
    # =========================================================
    def run_visualization(self):
        """
        Execute visualization pipeline.

        Returns:
            None
        """

        logger.info(
            "STEP 6 — Starting visualization pipeline..."
        )

        visualizer = (
            WeatherVisualizer()
        )

        visualizer.run_pipeline()

        logger.info(
            "Visualization pipeline completed."
        )

    # =========================================================
    # STEP 7 — REPORT GENERATION
    # =========================================================
    def run_report_generation(self):
        """
        Execute report generation pipeline.

        Returns:
            None
        """

        logger.info(
            "STEP 7 — Starting report generation..."
        )

        report_generator = (
            WeatherReportGenerator()
        )

        report_generator.run_pipeline()

        logger.info(
            "Report generation completed."
        )

    # =========================================================
    # COMPLETE END-TO-END PIPELINE
    # =========================================================
    def run_complete_pipeline(self):
        """
        Execute complete weather pipeline.

        Returns:
            None
        """

        logger.info(
            "=============================================="
        )

        logger.info(
            "Starting Weather Forecast Application Pipeline"
        )

        pipeline_start_time = datetime.now()

        try:

            # ======================================
            # STEP 1 — DATA GENERATION
            # ======================================
            generated_df = (
                self.run_data_generation()
            )

            # ======================================
            # STEP 2 — PREPROCESSING
            # ======================================
            cleaned_df = (
                self.run_preprocessing()
            )

            # ======================================
            # STEP 3 — INGESTION
            # ======================================
            ingested_df = (
                self.run_ingestion()
            )

            # ======================================
            # STEP 4 — ANALYTICS
            # ======================================
            analytics_outputs = (
                self.run_analytics()
            )

            # ======================================
            # STEP 5 — ALERT ENGINE
            # ======================================
            alerts_df = (
                self.run_alert_engine()
            )

            # ======================================
            # STEP 6 — VISUALIZATION
            # ======================================
            self.run_visualization()

            # ======================================
            # STEP 7 — REPORT GENERATION
            # ======================================
            self.run_report_generation()

            # ======================================
            # PIPELINE COMPLETION SUMMARY
            # ======================================
            pipeline_end_time = (
                datetime.now()
            )

            total_runtime = (
                pipeline_end_time
                - pipeline_start_time
            )

            logger.info(
                "Weather Forecast Pipeline executed successfully."
            )

            logger.info(
                "Total runtime: %s",
                total_runtime,
            )

            logger.info(
                "=============================================="
            )

            # ======================================
            # TERMINAL SUMMARY
            # ======================================
            print(
                "\n=============================================="
            )

            print(
                "Weather Forecast & Alert Pipeline Completed"
            )

            print(
                "=============================================="
            )

            print(
                f"Generated Records : {len(generated_df)}"
            )

            print(
                f"Cleaned Records   : {len(cleaned_df)}"
            )

            print(
                f"Ingested Records  : {len(ingested_df)}"
            )

            print(
                f"Generated Alerts  : {len(alerts_df)}"
            )

            print(
                f"Pipeline Runtime  : {total_runtime}"
            )

            print(
                "=============================================="
            )

            print(
                "\nGenerated Outputs:"
            )

            print(
                "- data/raw/"
            )

            print(
                "- data/processed/"
            )

            print(
                "- db/weather_alerts.db"
            )

            print(
                "- outputs/charts/"
            )

            print(
                "- outputs/reports/"
            )

            print(
                "- outputs/weather_app.log"
            )

            print(
                "==============================================\n"
            )

        except Exception as error:

            logger.exception(
                "Pipeline execution failed."
            )

            print(
                "\nPipeline execution failed."
            )

            print(
                f"Error: {str(error)}"
            )


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    pipeline = (
        WeatherForecastPipeline()
    )

    pipeline.run_complete_pipeline()
