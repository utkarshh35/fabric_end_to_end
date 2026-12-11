from airflow import DAG
from airflow.providers.microsoft.fabric.operators.run_item import MSFabricRunJobOperator

with DAG(
  dag_id="fabric_run_item_dag_1",
  catchup=False,
) as dag:

  # Notebook
  run_item = MSFabricRunJobOperator(
    task_id="runNotebookTask",
    fabric_conn_id="fabric-integration",
    workspace_id="df5e8658-e1ea-432d-a65b-a23bf34c38b3",  # ci_cd_imp
    item_id="81b9fdc7-3e21-464e-ab90-3a6e4c187e3f",  # Notebook_1
    job_type="RunNotebook",
    timeout=600,
    deferrable=True
  )

  # Task will run when DAG is triggered

  

