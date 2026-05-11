"""
Weather Pipeline Scheduler Module.

This module automates periodic execution of the
Weather Forecast & Alert Application pipeline.

Responsibilities:
- Automated synthetic weather generation
- Periodic preprocessing
- Database ingestion scheduling
- Forecast analytics execution
- Alert engine automation
- Report generation scheduling
- Visualization refresh automation
- End-to-end pipeline orchestration

Pipeline Workflow:
Synthetic Data Generation
        ↓
Preprocessing & Cleaning
        ↓
Database Ingestion
        ↓
Forecast Analytics
        ↓
Alert Engine
        ↓
Visualization
        ↓
Report Generation

System Benefits:
- Automated monitoring workflows
- Simulated real-time refresh cycles
- Reduced manual execution
- Scheduled analytics updates
- Continuous alert evaluation
- Dashboard-ready automation

Scheduling Strategy:
- Full refresh every N minutes
- Alert recalculation after ingestion
- Visualization refresh after analytics
- Report export after alerts

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import time
from datetime import datetime
from typing import Optional

from apscheduler.schedulers.blocking import (
    BlockingScheduler,
)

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


class WeatherPipelineScheduler:
    """
    Automated weather pipeline scheduler.
    """

    def __init__(
        self,
        refresh_interval_minutes: int = 60,
    ) -> None:
        """
        Initialize scheduler.

        Args:
            refresh_interval_minutes (int):
                Pipeline refresh frequency.
        """

        self.refresh_interval_minutes = (
            refresh_interval_minutes
        )

        self.scheduler = BlockingScheduler()

        logger.info(
            "WeatherPipelineScheduler initialized successfully."
        )

    # =========================================================
    # COMPLETE WEATHER PIPELINE
    # =========================================================
    def execute_pipeline(self) -> None:
        """
        Execute complete weather processing pipeline.

        Returns:
            None
        """

        logger.info(
            "=========================================="
        )

        logger.info(
            "Starting scheduled weather pipeline..."
        )

        pipeline_start_time = datetime.now()

        try:

            # ======================================
            # STEP 1 — SYNTHETIC DATA GENERATION
            # ======================================
            logger.info(
                "STEP 1 — Generating synthetic weather data..."
            )

            generator = (
                SyntheticWeatherGenerator(
                    forecast_hours=72,
                )
            )

            generated_df = (
                generator.run_pipeline()
            )

            logger.info(
                "Generated records: %d",
                len(generated_df),
            )

            # ======================================
            # STEP 2 — PREPROCESSING
            # ======================================
            logger.info(
                "STEP 2 — Preprocessing weather data..."
            )

            preprocessor = (
                WeatherDataPreprocessor()
            )

            cleaned_df = (
                preprocessor.run_pipeline()
            )

            logger.info(
                "Cleaned records: %d",
                len(cleaned_df),
            )

            # ======================================
            # STEP 3 — DATABASE INGESTION
            # ======================================
            logger.info(
                "STEP 3 — Ingesting data into database..."
            )

            ingestion_pipeline = (
                WeatherDataIngestion()
            )

            ingested_df = (
                ingestion_pipeline.run_pipeline()
            )

            logger.info(
                "Ingested records: %d",
                len(ingested_df),
            )

            # ======================================
            # STEP 4 — FORECAST ANALYTICS
            # ======================================
            logger.info(
                "STEP 4 — Running forecast analytics..."
            )

            analytics_engine = (
                WeatherAnalyticsEngine()
            )

            analytics_outputs = (
                analytics_engine.run_pipeline()
            )

            logger.info(
                "Forecast analytics completed successfully."
            )

            # ======================================
            # STEP 5 — ALERT ENGINE
            # ======================================
            logger.info(
                "STEP 5 — Generating weather alerts..."
            )

            alert_engine = (
                WeatherAlertEngine()
            )

            alerts_df = (
                alert_engine.run_pipeline()
            )

            logger.info(
                "Generated alerts: %d",
                len(alerts_df),
            )

            # ======================================
            # STEP 6 — VISUALIZATION
            # ======================================
            logger.info(
                "STEP 6 — Generating visualizations..."
            )

            visualizer = (
                WeatherVisualizer()
            )

            visualizer.run_pipeline()

            logger.info(
                "Visualization pipeline completed."
            )

            # ======================================
            # STEP 7 — REPORT GENERATION
            # ======================================
            logger.info(
                "STEP 7 — Generating reports..."
            )

            report_generator = (
                WeatherReportGenerator()
            )

            report_generator.run_pipeline()

            logger.info(
                "Report generation completed."
            )

            # ======================================
            # PIPELINE COMPLETION
            # ======================================
            pipeline_end_time = datetime.now()

            total_runtime = (
                pipeline_end_time
                - pipeline_start_time
            )

            logger.info(
                "Scheduled weather pipeline completed successfully."
            )

            logger.info(
                "Total pipeline runtime: %s",
                total_runtime,
            )

        except Exception as error:

            logger.exception(
                "Scheduled pipeline execution failed."
            )

            logger.error(
                "Error details: %s",
                str(error),
            )

        logger.info(
            "=========================================="
        )

    # =========================================================
    # START SCHEDULER
    # =========================================================
    def start_scheduler(self) -> None:
        """
        Start automated scheduler.

        Returns:
            None
        """

        logger.info(
            "Starting automated scheduler..."
        )

        logger.info(
            "Refresh interval: %d minutes",
            self.refresh_interval_minutes,
        )

        self.scheduler.add_job(
            func=self.execute_pipeline,
            trigger="interval",
            minutes=self.refresh_interval_minutes,
            id="weather_pipeline_job",
            replace_existing=True,
        )

        logger.info(
            "Weather pipeline scheduled successfully."
        )

        logger.info(
            "Press CTRL + C to stop scheduler."
        )

        try:

            self.scheduler.start()

        except (
            KeyboardInterrupt,
            SystemExit,
        ):

            logger.warning(
                "Scheduler stopped manually."
            )

    # =========================================================
    # SINGLE EXECUTION MODE
    # =========================================================
    def run_once(self) -> None:
        """
        Execute pipeline once without scheduling.

        Useful for:
        - debugging
        - local testing
        - manual execution

        Returns:
            None
        """

        logger.info(
            "Running pipeline in single-execution mode..."
        )

        self.execute_pipeline()

    # =========================================================
    # STOP SCHEDULER
    # =========================================================
    def stop_scheduler(self) -> None:
        """
        Stop active scheduler.

        Returns:
            None
        """

        logger.warning(
            "Stopping scheduler..."
        )

        self.scheduler.shutdown()

        logger.info(
            "Scheduler stopped successfully."
        )


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    scheduler = (
        WeatherPipelineScheduler(
            refresh_interval_minutes=60
        )
    )

    print(
        "\n======================================"
    )

    print(
        "Weather Forecast Scheduler Started"
    )

    print(
        "Pipeline refresh interval: 60 minutes"
    )

    print(
        "Press CTRL + C to stop scheduler"
    )

    print(
        "======================================\n"
    )

    # ==========================================
    # OPTION 1 — RUN ONCE
    # ==========================================
    scheduler.run_once()

    # ==========================================
    # OPTION 2 — START CONTINUOUS SCHEDULER
    # Uncomment below for continuous automation
    # ==========================================

    # scheduler.start_scheduler()
