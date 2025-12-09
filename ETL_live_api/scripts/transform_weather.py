import pandas as pd
import os
import json
import glob

def transform_weather_data():
    os.makedirs("../data/staged", exist_ok=True)

    latest_file = sorted(glob.glob("../data/raw/weather_*.json"))[-1]

    with open(latest_file, "r") as f:
        data = json.load(f)

    hourly = data["hourly"]

    df = pd.DataFrame({
        "time": hourly["time"],
        "temperature_c": hourly["temperature_2m"],
        "humidity_percent": hourly["relative_humidity_2m"],
        "wind_speed_kmph": hourly["windspeed_10m"] 
    })

    df["city"] = "Hyderabad"
    df["extracted_at"] = pd.Timestamp.now()

    df.to_csv("../data/staged/weather_transformed.csv", index=False)
    print("Weather data transformed successfully")

if __name__ == "__main__":
    transform_weather_data()
