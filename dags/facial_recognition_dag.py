import os.path
from datetime import datetime

from airflow import DAG
from airflow.sdk import task

from dag_utils.consts import IMAGE_TO_FIND, IMAGE_TO_FIND_DIRECTORY
from dag_utils.facial_recognition_utils.facial_recognition import find_similar_faces



with DAG(
        dag_id="facial_recognition_dag",
        catchup=False,
        start_date=datetime(2025, 1, 1),
) as dag:
    @task
    def find_face(threshold: float | None = None):
        return find_similar_faces(os.path.join(IMAGE_TO_FIND_DIRECTORY, IMAGE_TO_FIND), threshold)

    result = find_face()