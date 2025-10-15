FROM apache/airflow:latest
COPY requirements.txt /
RUN pip install --no-cache-dir "apache-airflow==3.1.0" -r /requirements.txt
USER root
RUN mkdir -p /opt/airflow/image_store
RUN sudo chmod -R a+rwx /opt/airflow/image_store
RUN apt-get update && apt-get install ffmpeg libsm6 libxext6  -y
