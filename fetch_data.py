import requests
import pandas as pd
from datetime import date, timedelta

API_KEY = "DEMO_KEY"  # Replace with your NASA API key from https://api.nasa.gov/

def fetch_neo_data():
    today = date.today()
    start_date = today - timedelta(days=7)
    url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={start_date}&end_date={today}&api_key={API_KEY}"
    r = requests.get(url)
    data = r.json()["near_earth_objects"]

    all_objects = []
    for day, neos in data.items():
        for obj in neos:
            all_objects.append({
                "date": day,
                "name": obj["name"],
                "magnitude": obj["absolute_magnitude_h"],
                "miss_distance": float(obj["close_approach_data"][0]["miss_distance"]["kilometers"]),
                "velocity": float(obj["close_approach_data"][0]["relative_velocity"]["kilometers_per_hour"])
            })

    df = pd.DataFrame(all_objects)
    df["date"] = pd.to_datetime(df["date"])
    return df

if __name__ == "__main__":
    df = fetch_neo_data()
    df.to_csv("neo_data.csv", index=False)
    print("✅ Data saved as neo_data.csv")
