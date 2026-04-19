import requests
from django.conf import settings
from wardrobe.integrations.weather_interfaces.weather_provider import WeatherProvider

class OpenWeatherStrategy(WeatherProvider):

    def get_weather(self, location, date):
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={settings.OPENWEATHER_API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            return {
                "location" : location,
                "date" : date,
                "temperature" : data["main"]["temp"],
                "condition" : data["weather"][0]["main"]
            }
        
        except Exception:
            raise None