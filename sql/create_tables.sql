CREATE TABLE IF NOT EXISTS weather_hourly (
    timestamp TIMESTAMP,
    temperature_c FLOAT,
    precipitation_mm FLOAT,
    wind_speed_kmh FLOAT,
    loaded_at TIMESTAMP
);
