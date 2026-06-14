import requests

import json
from pathlib import Path


OUTPUT_DIR = Path("data/raw")




def fetch_weather_data():
    url = "https://archive-api.open-meteo.com/v1/archive"

    params = {
        "latitude": 52.52,
        "longitude": 13.41,
        "start_date": "2024-01-01",
        "end_date": "2024-01-07",
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "temperature_2m_mean",
            "precipitation_sum",
        ],
        "timezone": "Europe/Berlin",
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()



def save_raw_data(data):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "weather_berlin.json"

    with output_file.open(mode="w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

    print(f"Raw weather data saved to: {output_file}")


def main():
    print("Starting weather data extraction...")

    weather_data = fetch_weather_data()
    save_raw_data(weather_data)

    print("Extraction finished.")


if __name__ == "__main__":
    main()