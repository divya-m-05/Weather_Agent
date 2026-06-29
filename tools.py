# tools.py

import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    """
    Fetch current weather information for a given city.
    """

    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        weather_info = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
            "condition": data["weather"][0]["description"]
        }

        return weather_info


    except requests.exceptions.HTTPError:
        return {
            "error": "City not found. Please provide a valid city name."
        }


    except requests.exceptions.ConnectionError:
        return {
            "error": "Unable to connect to weather service."
        }


    except requests.exceptions.Timeout:
        return {
            "error": "Weather API request timed out."
        }


    except Exception as e:
        return {
            "error": str(e)
        }