
from datetime import timedelta

import pendulum

from airflow import DAG
from airflow.operators.bash import BashOperator


# Paths inside the Airflow Docker container
PROJECT_ROOT = "/opt/airflow/project"
DLT_DIR = f"{PROJECT_ROOT}/dlt_pipeline"
DBT_DIR = f"{PROJECT_ROOT}/walmart_end_to_end_de_project_dbt"
STATUS_DIR = f"{PROJECT_ROOT}/orchestration/status"


default_args = {
    "owner": "rajat",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="walmart_end_to_end_pipeline",
    description="Walmart DLT ingestion and dbt transformation pipeline",
    default_args=default_args,
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    tags=["walmart", "dlt", "dbt", "snowflake"],
) as dag:

    start_pipeline = BashOperator(
        task_id="start_pipeline",
        bash_command=f"""
        set -e
        mkdir -p "{STATUS_DIR}"
        rm -f "{STATUS_DIR}"/*.txt
        echo "Pipeline started at $(date -u)" \
            > "{STATUS_DIR}/pipeline_started.txt"
        """,
    )

    load_dlt = BashOperator(
        task_id="load_dlt",
        bash_command=f"""
        set -e
        cd "{DLT_DIR}"
        python load.py
        echo "DLT load completed at $(date -u)" \
            > "{STATUS_DIR}/load_complete.txt"
        """,
        execution_timeout=timedelta(hours=2),
    )

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command=f"""
        set -e
        cd "{DBT_DIR}"
        dbt run
        echo "dbt run completed at $(date -u)" \
            > "{STATUS_DIR}/dbt_run_complete.txt"
        """,
        execution_timeout=timedelta(hours=2),
    )

    test_dbt = BashOperator(
        task_id="test_dbt",
        bash_command=f"""
        set -e
        cd "{DBT_DIR}"
        dbt test
        echo "dbt tests completed at $(date -u)" \
            > "{STATUS_DIR}/dbt_test_complete.txt"
        """,
        execution_timeout=timedelta(hours=1),
    )

    generate_dbt_docs = BashOperator(
        task_id="generate_dbt_docs",
        bash_command=f"""
        set -e
        cd "{DBT_DIR}"
        dbt docs generate
        echo "dbt docs generated at $(date -u)" \
            > "{STATUS_DIR}/docs_complete.txt"
        """,
        execution_timeout=timedelta(hours=1),
    )

    complete_pipeline = BashOperator(
        task_id="complete_pipeline",
        bash_command=f"""
        set -e
        echo "Pipeline completed at $(date -u)" \
            > "{STATUS_DIR}/pipeline_completed.txt"
        echo "Walmart pipeline completed successfully."
        """,
    )

    (
        start_pipeline
        >> load_dlt
        >> run_dbt
        >> test_dbt
        >> generate_dbt_docs
        >> complete_pipeline
    )
