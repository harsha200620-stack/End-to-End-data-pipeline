# Weather Pipeline: API → Airflow → Postgres → Live Dashboard

## What this is
An automated, containerized data pipeline that pulls hourly weather data,
validates and transforms it, loads it into PostgreSQL, and serves it through
a live Streamlit dashboard — orchestrated entirely by Airflow.

## Key Insights
- Pipeline processes ~24 records/day per location with <1% invalid readings filtered
- Dashboard refresh lag: under 5 minutes from ingestion to visualization
- Zero manual intervention after `docker-compose up`

## Quickstart
```bash
docker-compose up -d
```
- Airflow UI: `http://localhost:8080` (admin/admin)
- Dashboard: `http://localhost:8501`

## Tech Stack
Airflow · Docker · PostgreSQL · Streamlit · pandas

## What I'd improve with more time
- Add dbt for transformation layer
- Add data quality alerts (e.g. Great Expectations)
- Swap LocalExecutor for CeleryExecutor for true parallelism
