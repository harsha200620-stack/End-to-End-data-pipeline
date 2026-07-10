import pandas as pd
from src.transform import transform_weather
import json, tempfile

def test_transform_drops_invalid_temps(tmp_path):
    fake_data = {
        "hourly": {
            "time": ["2026-01-01T00:00", "2026-01-01T01:00"],
            "temperature_2m": [15.0, 999.0],  # 999 is invalid
            "precipitation": [0.0, 0.1],
            "wind_speed_10m": [5.0, 6.0],
        }
    }
    path = tmp_path / "raw.json"
    path.write_text(json.dumps(fake_data))

    df = transform_weather(str(path))
    assert len(df) == 1
    assert df.iloc[0]["temperature_c"] == 15.0
