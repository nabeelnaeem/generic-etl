from datetime import datetime
from airflow.decorators import dag, task
from etl.core.runner import run_job  # from our mounted package

DEFAULT_JOB = "/opt/airflow/dags/jobs/customers_csv_to_pg.yaml"


@dag(
    schedule=None,                  # run on-demand
    start_date=datetime(2024, 1, 1),
    catchup=False,
    default_args={"retries": 0},
    tags=["generic-etl"],
)
def generic_etl():
    @task
    def run(job_path: str = DEFAULT_JOB):
        # You could also accept a conf param via Trigger DAG UI and pass it here
        rows, cols = run_job(job_path)
        print(f"ETL completed. Rows={rows}, Cols={cols}")

    run()


dag = generic_etl()
