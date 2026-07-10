import json
import pandas as pd

def transform_weather(raw_path: str) -> pd.DataFrame:
    with open(raw_path) as f:
        data = json.load(f)

    hourly = data["hourly"]
    df = pd.DataFrame({
        "timestamp": pd.to_datetime(hourly["time"]),
        "temperature_c": hourly["temperature_2m"],
        "precipitation_mm": hourly["precipitation"],
        "wind_speed_kmh": hourly["wind_speed_10m"],
    })

    # Basic data quality checks — worth calling out in your README
    df = df.dropna(subset=["timestamp"])
    df = df[df["temperature_c"].between(-60, 60)]  # sanity bounds
    df["loaded_at"] = pd.Timestamp.utcnow()

    return df
