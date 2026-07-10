from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Dynamically add the 'src' folder to sys.path so IDEs can resolve the modules
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(project_root, "src"))

# Fallback for Docker
sys.path.append("/opt/airflow/src")

from extract import extract_weather
from transform import transform_weather
from load import load_to_postgres

default_args = {
    "owner": "you",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

def run_extract(**context):
    path = extract_weather()
    context["ti"].xcom_push(key="raw_path", value=path)

def run_transform(**context):
    raw_path = context["ti"].xcom_pull(task_ids="extract", key="raw_path")
    df = transform_weather(raw_path)
    context["ti"].xcom_push(key="row_count", value=len(df))
    
    airflow_home = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
    staged_path = os.path.join(airflow_home, "data", "staged.parquet")
    df.to_parquet(staged_path)

def run_load(**context):
    import pandas as pd
    airflow_home = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
    staged_path = os.path.join(airflow_home, "data", "staged.parquet")
    df = pd.read_parquet(staged_path)
    load_to_postgres(df)

with DAG(
    dag_id="weather_pipeline",
    default_args=default_args,
    schedule_interval="@hourly",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["portfolio", "weather"],
) as dag:

    extract_task = PythonOperator(task_id="extract", python_callable=run_extract)
    transform_task = PythonOperator(task_id="transform", python_callable=run_transform)
    load_task = PythonOperator(task_id="load", python_callable=run_load)

    extract_task >> transform_task >> load_task
