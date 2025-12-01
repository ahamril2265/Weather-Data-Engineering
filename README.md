# 🌤 Weather Data Engineering Pipeline

An end-to-end **Data Engineering project** that automates weather data ingestion, transformation, storage, and visualization using **Apache Airflow, PostgreSQL, and Dash**.

---

## 🚀 Project Architecture


---

## 📌 Features

### ✔ Automated ETL using Apache Airflow  
- Hourly extraction of weather data  
- Data cleaning + transformation  
- Load into PostgreSQL Data Warehouse  
- Retry logic, logging, scheduling  

### ✔ Data Warehouse  
- Stored in PostgreSQL (`weather_dw`)  
- Fact table: `weather_data`  

### ✔ Analytics Dashboard  
- Built using Plotly Dash  
- Interactive temperature, humidity, dewpoint charts  

---

## 📁 Project Structure

weather-data-engineering/
│
├── dags/
│ └── weather_dag.py
│
├── scripts/
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ └── app.py
│
├── data/
│ └── weather_export.csv (optional)
│
├── requirements.txt
└── README.md


---

## ▶️ Running the Backend (Airflow)

### Initialize Airflow DB
```bash
airflow db init

airflow scheduler

airflow webserver -p 8080

PostgreSQL Table Schema
    CREATE TABLE weather_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    temperature REAL,
    humidity REAL,
    dewpoint REAL,
    load_time TIMESTAMP
);



✨ Author

Ahamed Mohaideen
Data Engineering Learner • Python • PostgreSQL • Airflow • Dash