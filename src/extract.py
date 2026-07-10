import requests
import json
from datetime import datetime
from pathlib import Path

import os

LAT, LON = 40.71, -74.01  # New York, swap as needed
AIRFLOW_HOME = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
RAW_DIR = Path(AIRFLOW_HOME) / "data" / "raw"

def extract_weather():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LAT}&longitude={LON}"
        f"&hourly=temperature_2m,precipitation,wind_speed_10m"
        f"&timezone=auto"
    )
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()

    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
    out_path = RAW_DIR / f"weather_{ts}.json"
    out_path.write_text(json.dumps(resp.json()))
    return str(out_path)

if __name__ == "__main__":
    print(extract_weather())
