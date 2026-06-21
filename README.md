# Weather Data Engineering Pipeline

An automated ETL pipeline that extracts weather forecast data from a public API, transforms and stores it in PostgreSQL, and visualizes insights through an interactive Dash dashboard.

---

## Project Overview

This project demonstrates core Data Engineering concepts:

- Data Extraction from APIs
- Data Transformation using Pandas
- Data Loading into PostgreSQL
- Workflow Orchestration with Apache Airflow
- Interactive Analytics Dashboard with Plotly Dash

The pipeline runs on a scheduled basis and processes weather measurements including:

- Temperature
- Humidity
- Dew Point

---

## Architecture

```text
                 Open-Meteo API
                         │
                         ▼
                 Extract Layer
                  (requests)
                         │
                         ▼
                Raw JSON Storage
                         │
                         ▼
                Transform Layer
                   (Pandas)
                         │
                         ▼
                  Clean CSV
                         │
                         ▼
                 PostgreSQL
                         │
                         ▼
                  Dash App
```

---

## Tech Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| Orchestration | Apache Airflow |
| Data Processing | Pandas |
| Database | PostgreSQL |
| Visualization | Plotly Dash |
| API Source | Open-Meteo |

---

## Features

### Data Extraction

- Connects to Open-Meteo Weather API
- Retrieves hourly weather observations
- Stores raw responses for processing

### Data Transformation

- Parses JSON records
- Converts timestamps
- Creates structured weather datasets

### Data Loading

- Loads processed data into PostgreSQL
- Stores historical weather records
- Supports analytics queries

### Dashboard

- Temperature trends
- Humidity analysis
- Dew Point visualization

### Workflow Orchestration

- Automated scheduling with Airflow
- Retry logic
- Task dependencies

---

## Project Structure

```text
weather-data-engineering/
│
├── dags/
│   └── weather_dag.py
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## Airflow Workflow

```text
extract_weather
        │
        ▼
transform_weather
        │
        ▼
load_weather
```

---

## PostgreSQL Schema

```sql
CREATE TABLE weather_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    temperature REAL,
    humidity REAL,
    dewpoint REAL,
    load_time TIMESTAMP
);
```

---

## Running the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Airflow

```bash
airflow db init

airflow scheduler

airflow webserver -p 8080
```

### Run Dashboard

```bash
python scripts/app.py
```

---

## Future Improvements

- Docker Deployment
- Data Quality Validation
- Incremental Loads
- Schema Enforcement
- Great Expectations Integration
- Grafana Monitoring
- Cloud Storage Integration
- Kafka Streaming Pipeline

---

## Author

**Ahamed Rilwan**

GitHub: https://github.com/ahamril2265

LinkedIn: https://www.linkedin.com/in/ahamedrilwan
