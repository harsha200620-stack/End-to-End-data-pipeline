import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import os

DB_URL = os.environ.get("DB_URL", "postgresql://airflow:airflow@postgres/airflow")

st.set_page_config(page_title="Weather Pipeline Dashboard", layout="wide")
st.title("🌤️ Live Weather Pipeline")

@st.cache_data(ttl=300)
def load_data():
    try:
        engine = create_engine(DB_URL)
        return pd.read_sql("SELECT * FROM weather_hourly ORDER BY timestamp DESC LIMIT 500", engine)
    except Exception as e:
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("No data available yet. Please run the Airflow pipeline first.")
else:
    col1, col2, col3 = st.columns(3)
    col1.metric("Latest Temp (°C)", f"{df.iloc[0]['temperature_c']:.1f}")
    col2.metric("Latest Wind (km/h)", f"{df.iloc[0]['wind_speed_kmh']:.1f}")
    col3.metric("Rows loaded", len(df))

    st.line_chart(df.set_index("timestamp")[["temperature_c"]])
    st.bar_chart(df.set_index("timestamp")[["precipitation_mm"]])
    st.dataframe(df.head(50))
