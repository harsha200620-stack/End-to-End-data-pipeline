import pandas as pd
from sqlalchemy import create_engine
import os

DB_URL = os.environ.get("DB_URL", "postgresql://airflow:airflow@postgres/airflow")

def load_to_postgres(df: pd.DataFrame, table_name: str = "weather_hourly"):
    engine = create_engine(DB_URL)
    df.to_sql(table_name, engine, if_exists="append", index=False)
