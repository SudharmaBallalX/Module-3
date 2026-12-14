import requests


def get_weather(city):

    try:
        # Get city coordinates
        url = "https://geocoding-api.open-meteo.com/v1/search"

        response = requests.get(
            url,
            params={"name": city, "count": 1},
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if not data.get("results"):
            return "City not found"

        location = data["results"][0]

        lat = location["latitude"]
        lon = location["longitude"]

        # Get weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m"
            },
            timeout=10
        )

        response.raise_for_status()

        weather = response.json()["current"]

        return {
            "city": location["name"],
            "temperature": weather["temperature_2m"],
            "humidity": weather["relative_humidity_2m"]
        }

    except requests.RequestException as error:
        return f"Weather API error: {error}"