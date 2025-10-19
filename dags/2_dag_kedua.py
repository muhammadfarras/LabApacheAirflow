from airflow import DAG # Import DAG
from datetime import datetime, timedelta
from airflow.sdk import dag, task, chain


default_args = {
    'owner' : 'code_farras',
    'retries' : '5',
    'retry_delay' : timedelta(minutes=5)
}

@dag(
    description='Learn to create Directed Acyclic Graph',
    start_date=datetime(2025,10,19), #this part decide when is the DAG run for the 1st time
    schedule= '@once', # bisa juga menggunakan ekspresi CRON,
    default_args=default_args # Banyak macamnya liat catatan
)

def dag_kedua():

    @task.bash
    def task_pertama() -> str:
        return "echo Bismillah"

    
    @task.bash
    def task_akhir() -> str:
        return "echo Alhamdulillah"
    

    chain(task_pertama(), task_akhir())

dag_kedua()