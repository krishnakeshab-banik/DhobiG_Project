# from wardrobe.repositories.postgres.postgres_weather_cache_repository import PostgresWeatherCacheRepository
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.integrations.factories.weather_factory import WeatherFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_required_fields,
    validate_string_length,
    ValidationException
)

from datetime import datetime

class WeatherCacheService:
    repo = RepositoryFactory.get_weather_cache_repository()

    @staticmethod
    def get_weather(location, date):

        # 🔐 SECURITY START
        validate_required_fields(
            {"location": location, "date": date},
            ["location", "date"]
        )

        validate_string_length(location, "location", max_length=255)

        # safe date parsing
        if isinstance(date, str):
            try:
                date = datetime.fromisoformat(date)
            except:
                raise ValidationException("Invalid date format")
        elif not isinstance(date, datetime):
            raise ValidationException("date must be datetime or ISO string")
        # 🔐 SECURITY END

        cached = WeatherCacheService.repo.get_cached_weather(location, date)

        if cached:
            event_manager.notify({
                "event_type": "WEATHER_CACHE_HIT",
                "user_id": None,
                "data": {
                    "location": location,
                    "date": str(date)
                }
            })

            return {
                "temperature": cached.temperature,
                "condition": cached.condition,
                "source": "cache"
            }
        
        provider = WeatherFactory.get_provider()
        weather_data = provider.get_weather(location, date)

        if not weather_data:
            event_manager.notify({
                "event_type": "WEATHER_API_UNAVAILABLE",
                "user_id": None,
                "data": {
                    "location": location,
                    "date": str(date)
                }
            })

            return {
                "temperature": None,
                "condition": "Unavailable",
                "source": "fallback"
            }
        
        # 🔐 SECURITY START (basic structure validation)
        if not isinstance(weather_data, dict):
            raise ValidationException("Invalid weather response")

        if "temperature" not in weather_data or "condition" not in weather_data:
            raise ValidationException("Incomplete weather data")
        # 🔐 SECURITY END

        WeatherCacheService.repo.save_weather(weather_data)

        event_manager.notify({
            "event_type": "WEATHER_API_CALLED",
            "user_id": None,
            "data": {
                "location": location,
                "date": str(date)
            }
        })

        return {
            "temperature": weather_data["temperature"],
            "condition": weather_data["condition"],
            "source": "api"
        }