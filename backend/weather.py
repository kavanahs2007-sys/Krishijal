
import requests


# Approximate coordinates for Chamarajanagar
LATITUDE = 11.9235
LONGITUDE = 76.9398


def get_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": "temperature_2m,relative_humidity_2m,precipitation",
        "daily": "precipitation_sum,precipitation_probability_max",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        return {
            "temperature": data["current"]["temperature_2m"],
            "humidity": data["current"]["relative_humidity_2m"],
            "current_precipitation": data["current"]["precipitation"],
            "forecast_rainfall": data["daily"]["precipitation_sum"][0],
            "rain_probability": data["daily"]["precipitation_probability_max"][0]
        }

    except requests.RequestException as error:
        return {
            "error": "Unable to fetch weather data",
            "details": str(error)
        }
