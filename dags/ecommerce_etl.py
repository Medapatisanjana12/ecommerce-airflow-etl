from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

from etl_scripts.ingest import ingest_raw_data
from etl_scripts.transform_logic import transform_and_validate_data
from etl_scripts.load import load_fact_data_incrementally

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="ecommerce_etl",
    default_args=default_args,
    description="E-Commerce ETL Pipeline",
    schedule="@daily",
    start_date=datetime(2026, 7, 20),
    catchup=False,
    tags=["etl", "ecommerce"],
) as dag:

    ingest_task = PythonOperator(
        task_id="ingest_raw_data",
        python_callable=ingest_raw_data,
    )

    transform_task = PythonOperator(
        task_id="transform_and_validate_data",
        python_callable=transform_and_validate_data,
    )

    load_task = PythonOperator(
        task_id="load_fact_data_incrementally",
        python_callable=load_fact_data_incrementally,
    )

    ingest_task >> transform_task >> load_task
