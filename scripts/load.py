import psycopg2
import pandas as pd
from datetime import datetime

def load_to_postgres():
    df = pd.read_csv("transformed_weather.csv")

    conn = psycopg2.connect(
        dbname="weather_dw",
        user="postgres",
        password="your_password_here",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO weather_data (timestamp, temperature, humidity, dewpoint, load_time)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row["timestamp"],
            row["temperature"],
            row["humidity"],
            row["dewpoint"],
            datetime.now()
        ))

    conn.commit()
    cursor.close()
    conn.close()

    print("Weather data loaded into PostgreSQL successfully.")
