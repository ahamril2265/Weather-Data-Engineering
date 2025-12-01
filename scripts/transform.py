import json
import pandas as pd
from datetime import datetime

def transform_weather_data():
    with open("raw_weather.json", "r") as f:
        data = json.load(f)

    timestamps = data["hourly"]["time"]
    temperatures = data["hourly"]["temperature_2m"]
    humidity = data["hourly"]["relativehumidity_2m"]
    dewpoint = data["hourly"]["dewpoint_2m"]

    df = pd.DataFrame({
        "timestamp": pd.to_datetime(timestamps),
        "temperature": temperatures,
        "humidity": humidity,
        "dewpoint": dewpoint
    })

    df.to_csv("transformed_weather.csv", index=False)

    print("Weather data transformed successfully.")
