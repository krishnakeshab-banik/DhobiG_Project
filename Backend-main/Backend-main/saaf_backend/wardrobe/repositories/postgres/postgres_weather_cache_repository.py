from wardrobe.models.weather_cache_model import WeatherCache
from wardrobe.repositories.interfaces.weather_cache_repository_interface import IWeatherCacheRepository

class PostgresWeatherCacheRepository(IWeatherCacheRepository):

    def get_cached_weather(self, location, date):
        return WeatherCache.objects.filter(
            location=location,
            date=date
        ).first()
    
    def save_weather(self, data):
        return WeatherCache.objects.create(**data)
    
    