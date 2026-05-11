"""
Centralized Logging Configuration Module.

This module provides a production-ready logging system for the
Weather Forecast & Alert Application.

Features:
- Console + file logging
- Rotating log support
- Standardized log formatting
- Configurable log levels
- Safe logger initialization
- Reusable across all modules

This logger is used throughout the project for:
- Pipeline execution tracking
- Database operation monitoring
- Alert engine debugging
- API request tracing
- Scheduler monitoring
- Error diagnostics

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional


LOG_FORMAT: str = (
    "%(asctime)s | %(levelname)-8s | %(name)s | "
    "%(filename)s:%(lineno)d | %(message)s"
)

DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"


def setup_logger(
    logger_name: str,
    log_file: str = "outputs/weather_app.log",
    log_level: int = logging.INFO,
    max_bytes: int = 5 * 1024 * 1024,
    backup_count: int = 3,
) -> logging.Logger:
    """
    Configure and return a reusable logger instance.

    This function creates:
    - Console logger
    - Rotating file logger

    Args:
        logger_name (str):
            Name of the logger instance.

        log_file (str):
            Path to the log file.

        log_level (int):
            Logging severity level.

        max_bytes (int):
            Maximum size of log file before rotation.

        backup_count (int):
            Number of backup log files to keep.

    Returns:
        logging.Logger:
            Configured logger instance.
    """

    logger: logging.Logger = logging.getLogger(logger_name)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(log_level)

    # Ensure output directory exists
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        fmt=LOG_FORMAT,
        datefmt=DATE_FORMAT,
    )

    # ==========================================
    # Console Handler
    # ==========================================
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)

    # ==========================================
    # Rotating File Handler
    # ==========================================
    file_handler = RotatingFileHandler(
        filename=log_file,
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding="utf-8",
    )

    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    # ==========================================
    # Attach Handlers
    # ==========================================
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False

    logger.info("Logger initialized successfully.")

    return logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """
    Retrieve a configured logger instance.

    Args:
        name (Optional[str]):
            Name of the logger.

    Returns:
        logging.Logger:
            Reusable logger object.
    """

    return setup_logger(
        logger_name=name or "weather_app"
    )


# ==========================================
# Default Application Logger
# ==========================================
logger = get_logger("weather_app")


if __name__ == "__main__":
    logger.info("Weather Forecast & Alert Application logger test.")

    logger.debug("Debug log example.")
    logger.warning("Warning log example.")
    logger.error("Error log example.")
    logger.critical("Critical log example.")
