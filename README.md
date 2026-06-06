# Hybrid ELT Pipeline (Project 2)

A hybrid data engineering pipeline combining Python-based ELT processing with Airflow orchestration and Dockerized infrastructure. The project demonstrates how raw data is ingested, transformed, and loaded into a structured data model for analytics use cases.

---

## 📌 Overview

This project implements a real-world ELT workflow with two execution modes:

### 1. Script-Based Pipeline (Core ELT Flow)
Python scripts handle end-to-end data processing:
- **Extract**: Raw data from CSV sources.
- **Transform**: Clean and normalize datasets.
- **Load**: Processed data into a structured database.

### 2. Orchestration Layer (Airflow)
Airflow DAGs automate and manage pipeline execution:
- Workflow scheduling.
- Task dependency management.
- Pipeline monitoring and retries.

---

## 🏗️ Architecture

```text
CSV Data Source
       |
       v
scripts/extract_data.py
       |
       v
scripts/clean_data.py
       |
       v
scripts/load_data.py
       |
       v
scripts/elt_pipeline.py (Entry Point)
       |
       v
Database (SQLite/PostgreSQL)
       |
       └───────────────► Airflow DAGs (airflow/dags/)
                         Automates full pipeline execution
```
---

## ⚙️ Components

### 📥 Ingestion Layer
- Reads raw data from CSV files
- Prepares structured input for processing

### 🔄 Transformation Layer
- Cleans missing and inconsistent data
- Applies business logic transformations

### 📤 Loading Layer
- Loads processed data into database tables

### 🤖 Orchestration Layer (Airflow)
- Automates pipeline execution
- Handles scheduling and monitoring
- Enables production-style workflow management

---

## 🧠 Engineering Highlights

- Hybrid architecture: script-based + Airflow orchestration
- Modular ELT design with separation of concerns
- Reusable Python ETL components
- Production-style workflow simulation
- Containerized environment using Docker

---

## 🧰 Tech Stack

- Python (ETL processing)
- SQL (Data modeling)
- Apache Airflow (Orchestration)
- Docker & Docker Compose (Infrastructure)
- SQLite / PostgreSQL (Storage)

---

## 🔄 Execution Modes

### ▶ Manual Execution
```bash
python scripts/elt_pipeline.py
```

### ▶ Airflow Execution

Triggered via DAGs in:
airflow/dags/
### 📁 Project Structure

scripts/              ETL pipeline logic (extract, transform, load)
airflow/dags/         Workflow orchestration (Airflow)
sql/                  SQL transformations
data/                 Source datasets
docker-compose.yml    Infrastructure setup

---

## 🚀 Outcome

This project demonstrates a production-style hybrid ELT system combining manual pipeline execution with automated orchestration, reflecting real-world data engineering workflows.
 
---
