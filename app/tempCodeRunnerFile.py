import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


def fetch_weather(city: str):
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url, timeout=5)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "temperature": int(data["main"]["temp"]),
        "description": data["weather"][0]["description"]
    }


print(fetch_weather("London"))