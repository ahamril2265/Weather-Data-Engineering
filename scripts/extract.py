import requests
import json
from datetime import datetime

def extract_weather_data():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 13.0827,
        "longitude": 80.2707,
        "hourly": "temperature_2m,relativehumidity_2m,dewpoint_2m"
    }

    response = requests.get(url, params=params)
    data = response.json()

    with open("raw_weather.json", "w") as f:
        json.dump(data, f)

    print("Weather data extracted successfully.")
