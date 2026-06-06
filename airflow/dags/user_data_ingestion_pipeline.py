
from airflow import DAG 
from airflow.operators.python import PythonOperator 
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from datetime import datetime 
import requests 
import csv 
import os 
import logging
import json

#EXTRACT

def extract_data():
    # Fetching real data from a public API 
    response = requests.get('https://randomuser.me/api/')  
    data = response.json()
    logging.info(f"Extracted data successfully") 
    return data

# LOAD TO POSTGRES

def load_to_postgres(ti):
    extracted_data = ti.xcom_pull(task_ids='extract_user_data')
    
    user = extracted_data['results'][0]
    name = f"{user['name']['first']} {user['name']['last']}"
    email = user['email']

    pg_hook = PostgresHook(postgres_conn_id='postgres_default')

    insert_sql = """
      INSERT INTO raw_users (name, email)
      VALUES (%s, %s)
      ON CONFLICT (email) DO NOTHING;
    """
    
    pg_hook.run(insert_sql, parameters=(name, email))

    print(f"Successfully loaded {name} into Postgres! 🚀")
   
#DAG

with DAG( 
    dag_id="user_data_ingestion_pipeline", 
    start_date=datetime(2024, 1, 1), 
    schedule_interval="@daily", 
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_user_data", 
        python_callable=extract_data
    )

    load_task = PythonOperator(
        task_id="load_to_postgres", 
        python_callable=load_to_postgres
    )

    transform_data = PostgresOperator(
        task_id='transform_data',
        postgres_conn_id='postgres_default',
        sql='transform.sql'
    )

    extract_task >> load_task >> transform_data
