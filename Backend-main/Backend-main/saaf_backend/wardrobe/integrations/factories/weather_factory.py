from wardrobe.integrations.weather_strategies.openweather_strategy import OpenWeatherStrategy

class WeatherFactory:

    @staticmethod
    def get_provider(provider="openweather"):
        if provider == "openweather":
            return OpenWeatherStrategy()
        raise Exception("Invalid weather provider")