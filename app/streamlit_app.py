"""
Premium Power BI-Style Streamlit Dashboard.

This dashboard provides an enterprise-style weather monitoring
and alert visualization platform for the
Weather Forecast & Alert Application.

Features:
- Executive KPI cards
- Real-time weather monitoring
- Multi-city weather analytics
- Interactive Plotly charts
- Alert monitoring panel
- Forecast trend analysis
- Operational insights dashboard
- Dark-theme Power BI inspired UI
- Download-ready analytics interface

Dashboard Sections:
1. Executive Overview
2. Weather KPI Monitoring
3. Forecast Trend Analysis
4. Rainfall & Wind Analytics
5. Alert Monitoring Center
6. City Comparison Analytics
7. Operational Summary

Author: Akash Das
Project: Weather Forecast & Alert Application
"""

from __future__ import annotations

import streamlit as st

from app.dashboard_utils import (
    calculate_kpis,
    create_alert_distribution_chart,
    create_humidity_chart,
    create_rainfall_chart,
    create_temperature_trend_chart,
    create_wind_speed_chart,
    filter_city_data,
    format_humidity,
    format_temperature,
    format_wind_speed,
    generate_executive_summary,
    get_available_cities,
    load_alert_data,
    load_weather_data,
)

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# CUSTOM CSS STYLING
# =========================================================
st.markdown(
    """
    <style>

    .main {
        background-color: #0E1117;
        color: white;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }

    .metric-card {
        background: linear-gradient(
            135deg,
            #1E293B,
            #0F172A
        );
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #334155;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
    }

    .dashboard-title {
        font-size: 40px;
        font-weight: 700;
        color: #F8FAFC;
    }

    .dashboard-subtitle {
        color: #94A3B8;
        font-size: 18px;
    }

    .section-title {
        font-size: 26px;
        font-weight: 600;
        margin-top: 25px;
        margin-bottom: 10px;
        color: #E2E8F0;
    }

    .summary-box {
        background-color: #111827;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #334155;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# LOAD DATA
# =========================================================
weather_df = load_weather_data()

alert_df = load_alert_data()

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.title("⚙️ Dashboard Controls")

available_cities = get_available_cities(
    weather_df
)

selected_city = st.sidebar.selectbox(
    "Select City",
    available_cities,
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    ### 🌦️ Monitoring System

    Premium weather intelligence dashboard
    inspired by:
    - Power BI
    - Enterprise monitoring systems
    - Smart-grid analytics platforms
    """
)

st.sidebar.markdown("---")

st.sidebar.success(
    "Pipeline Status: Active"
)

# =========================================================
# FILTER DATA
# =========================================================
filtered_weather_df = filter_city_data(
    weather_df,
    selected_city,
)

# =========================================================
# HEADER
# =========================================================
st.markdown(
    """
    <div class="dashboard-title">
        🌦️ Weather Forecast & Alert Dashboard
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="dashboard-subtitle">
        Real-Time Forecast Monitoring • Alert Intelligence •
        Operational Weather Analytics
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# =========================================================
# KPI SECTION
# =========================================================
st.markdown(
    """
    <div class="section-title">
        📊 Executive KPI Overview
    </div>
    """,
    unsafe_allow_html=True,
)

kpis = calculate_kpis(
    filtered_weather_df,
    alert_df,
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "🌡️ Avg Temperature",
        format_temperature(
            kpis["avg_temperature"]
        ),
    )

with col2:
    st.metric(
        "💧 Avg Humidity",
        format_humidity(
            kpis["avg_humidity"]
        ),
    )

with col3:
    st.metric(
        "🌪️ Avg Wind Speed",
        format_wind_speed(
            kpis["avg_wind_speed"]
        ),
    )

with col4:
    st.metric(
        "🚨 Total Alerts",
        kpis["total_alerts"],
    )

with col5:
    st.metric(
        "🏙️ Cities Monitored",
        kpis["cities_monitored"],
    )

# =========================================================
# TEMPERATURE TREND
# =========================================================
st.markdown(
    """
    <div class="section-title">
        📈 Temperature Forecast Trend
    </div>
    """,
    unsafe_allow_html=True,
)

temperature_chart = (
    create_temperature_trend_chart(
        filtered_weather_df
    )
)

st.plotly_chart(
    temperature_chart,
    use_container_width=True,
)

# =========================================================
# ANALYTICS GRID
# =========================================================
st.markdown(
    """
    <div class="section-title">
        🌧️ Forecast Analytics
    </div>
    """,
    unsafe_allow_html=True,
)

col_left, col_right = st.columns(2)

with col_left:

    rainfall_chart = (
        create_rainfall_chart(
            filtered_weather_df
        )
    )

    st.plotly_chart(
        rainfall_chart,
        use_container_width=True,
    )

with col_right:

    humidity_chart = (
        create_humidity_chart(
            filtered_weather_df
        )
    )

    st.plotly_chart(
        humidity_chart,
        use_container_width=True,
    )

# =========================================================
# SECOND ANALYTICS ROW
# =========================================================
col_left_2, col_right_2 = st.columns(2)

with col_left_2:

    wind_chart = (
        create_wind_speed_chart(
            filtered_weather_df
        )
    )

    st.plotly_chart(
        wind_chart,
        use_container_width=True,
    )

with col_right_2:

    alert_chart = (
        create_alert_distribution_chart(
            alert_df
        )
    )

    st.plotly_chart(
        alert_chart,
        use_container_width=True,
    )

# =========================================================
# ALERT MONITORING CENTER
# =========================================================
st.markdown(
    """
    <div class="section-title">
        🚨 Alert Monitoring Center
    </div>
    """,
    unsafe_allow_html=True,
)

if alert_df.empty:

    st.success(
        "No active weather alerts detected."
    )

else:

    latest_alerts = (
        alert_df.sort_values(
            by="timestamp",
            ascending=False,
        )
        .head(15)
    )

    st.dataframe(
        latest_alerts,
        use_container_width=True,
        height=400,
    )

# =========================================================
# EXECUTIVE SUMMARY
# =========================================================
st.markdown(
    """
    <div class="section-title">
        🧠 Operational Summary
    </div>
    """,
    unsafe_allow_html=True,
)

summary_text = (
    generate_executive_summary(
        filtered_weather_df,
        alert_df,
    )
)

st.markdown(
    f"""
    <div class="summary-box">
        {summary_text.replace(chr(10), "<br>")}
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# RAW DATA EXPLORER
# =========================================================
st.markdown(
    """
    <div class="section-title">
        🗂️ Weather Dataset Explorer
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander(
    "View Weather Dataset"
):

    st.dataframe(
        filtered_weather_df,
        use_container_width=True,
        height=350,
    )

# =========================================================
# DOWNLOAD SECTION
# =========================================================
st.markdown(
    """
    <div class="section-title">
        ⬇️ Export Forecast Dataset
    </div>
    """,
    unsafe_allow_html=True,
)

csv_data = (
    filtered_weather_df.to_csv(
        index=False
    )
    .encode("utf-8")
)

st.download_button(
    label="Download Weather CSV Report",
    data=csv_data,
    file_name="weather_forecast_report.csv",
    mime="text/csv",
)

# =========================================================
# FOOTER
# =========================================================
st.markdown("---")

st.markdown(
    """
    <center>

    Built with ❤️ using:
    Streamlit • Plotly • SQLite • Pandas

    Weather Forecast & Alert Application
    © Akash Das

    </center>
    """,
    unsafe_allow_html=True,
)
