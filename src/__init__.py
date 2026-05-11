"""
Weather Forecast & Alert Application - Source Package.

This package contains all core modules for the Weather Forecast & Alert
Application pipeline, including synthetic weather data generation,
data preprocessing, database ingestion, forecast analytics,
rule-based alert evaluation, visualization, reporting,
automation scheduling, and backend API integration.

The system is designed to simulate real-world weather monitoring
and alerting platforms used in logistics, renewable energy,
agriculture, environmental monitoring, smart-grid operations,
public safety systems, and industrial automation workflows.

Key Capabilities:
- End-to-end weather analytics pipeline
  (simulation → preprocessing → storage → analysis → alerts → dashboard)
- Synthetic weather generation for offline execution and testing
- Rule-based alert engine for rain, heatwave, wind, humidity, and UV alerts
- Time-series weather storage using SQLite
- Forecast trend analysis and KPI generation
- Interactive dashboard visualization using Streamlit and Plotly
- REST API integration using FastAPI
- Automated scheduling and report generation
- Export-ready CSV and Excel reporting pipeline

System Highlights:
- Modular architecture for scalability and maintainability
- Config-driven workflow using YAML configuration files
- Robust error handling and centralized logging
- Separation of concerns across simulation, analytics, alerts, and UI layers
- Beginner-friendly yet production-oriented structure
- Extensible pipeline for future AQI, IoT, and ML integrations

Difficulty Level:
Beginner → Intermediate (Extendable to Advanced)

Tech Stack:
- Python
- Pandas, NumPy
- SQLite
- FastAPI
- Streamlit
- Plotly, Matplotlib
- APScheduler
- Faker
- PyYAML
- SQLAlchemy
- OpenPyXL

Use Cases:
- Weather monitoring dashboards
- Environmental analytics platforms
- Smart-grid weather risk monitoring
- Renewable energy forecasting support systems
- Logistics and outdoor planning systems
- Industrial automation monitoring solutions
- Educational forecasting and analytics projects

Future Enhancements:
- AQI and pollution monitoring integration
- IoT weather sensor integration
- SMS/Telegram/Email notifications
- ML-based weather forecasting
- Geospatial map visualization
- Multi-location enterprise monitoring systems

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

__version__ = "1.0.0"
__author__ = "Akash Das"
