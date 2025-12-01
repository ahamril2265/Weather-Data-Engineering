from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from extract import extract_weather_data
from transform import transform_weather_data
from load import load_to_postgres

default_args = {
    "owner": "ahamed",
    "retries": 2,
    "retry_delay": timedelta(minutes=2)
}

with DAG(
    dag_id="weather_etl_pipeline",
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule_interval=timedelta(hours=1),
    catchup=False
) as dag:

    task_extract = PythonOperator(
        task_id="extract_weather",
        python_callable=extract_weather_data
    )

    task_transform = PythonOperator(
        task_id="transform_weather",
        python_callable=transform_weather_data
    )

    task_load = PythonOperator(
        task_id="load_weather",
        python_callable=load_to_postgres
    )

    task_extract >> task_transform >> task_load
