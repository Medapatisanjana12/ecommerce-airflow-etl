# E-commerce ETL Pipeline using Apache Airflow

## Project Overview

This project demonstrates a complete ETL pipeline built using:

- Apache Airflow
- MySQL
- Docker
- Python
- Pandas
- Pytest

The pipeline:

1. Reads raw CSV order files
2. Loads them into a staging table
3. Validates records
4. Moves invalid records to quarantine
5. Transforms valid records
6. Loads them into a warehouse table

---

## Project Structure

```
ecommerce-etl/
├── dags/
├── etl_scripts/
├── sql/
├── tests/
├── data/
├── Dockerfile.etl
├── docker-compose.yml
└── README.md
```

---

## Run

```bash
docker compose up -d
```

Open

```
http://localhost:8085
```

---

## Run Data Generator

```bash
python -m etl_scripts.data_generator
```

---

## Run Ingestion

```bash
python -m etl_scripts.ingest
```

---

## Run Loader

```bash
python -m etl_scripts.load
```

---

## Run Tests

```bash
pytest tests
```

---

## Tech Stack

- Apache Airflow
- Docker
- MySQL
- Pandas
- Python
- Pytest
