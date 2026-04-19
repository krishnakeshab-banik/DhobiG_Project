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

class WeatherForecastService:
    forecast_repo = RepositoryFactory.get_weather_repository()
    cache_repo = RepositoryFactory.get_weather_cache_repository()

    @staticmethod
    def generate_trip_forecast(trip_id, destination, dates):

        # 🔐 SECURITY START
        validate_required_fields(
            {"trip_id": trip_id, "destination": destination, "dates": dates},
            ["trip_id", "destination", "dates"]
        )

        validate_string_length(destination, "destination", max_length=255)

        if not isinstance(dates, list):
            raise ValidationException("dates must be a list")

        if len(dates) > 30:
            raise ValidationException("Too many dates requested")
        # 🔐 SECURITY END

        provider = WeatherFactory.get_provider()
        forecast_data = []

        cache_hits = 0
        api_calls = 0
        unavailable = 0

        for date in dates:

            # 🔐 SECURITY START (safe date parsing)
            if isinstance(date, str):
                try:
                    date = datetime.fromisoformat(date)
                except:
                    raise ValidationException("Invalid date format in list")
            elif not isinstance(date, datetime):
                raise ValidationException("Invalid date type")
            # 🔐 SECURITY END

            existing = WeatherForecastService.forecast_repo.get_forecast_by_date(trip_id, date)
            if existing:
                continue

            cached = WeatherForecastService.cache_repo.get_cached_weather(destination, date)
            if cached:
                cache_hits += 1
                forecast_data.append({
                    "trip_id": trip_id,
                    "date": date,
                    "temperature": cached.temperature,
                    "condition": cached.condition
                })
                continue

            weather_data = provider.get_weather(destination, date)
            api_calls += 1

            if not weather_data:
                unavailable += 1
                forecast_data.append({
                    "trip_id": trip_id,
                    "date": date,
                    "temperature": None,
                    "condition": "Unavailable"
                })
                continue

            # 🔐 SECURITY START (API response validation)
            if not isinstance(weather_data, dict):
                raise ValidationException("Invalid weather response")

            if "temperature" not in weather_data or "condition" not in weather_data:
                raise ValidationException("Incomplete weather data")
            # 🔐 SECURITY END

            WeatherForecastService.cache_repo.save_weather(weather_data)

            forecast_data.append({
                "trip_id": trip_id,
                "date": date,
                "temperature": weather_data["temperature"],
                "condition": weather_data["condition"]
            })

        if forecast_data:
            WeatherForecastService.forecast_repo.bulk_create_forecast(forecast_data)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_GENERATED",
            "user_id": None,
            "data": {
                "trip_id": trip_id,
                "destination": destination,
                "days_requested": len(dates),
                "generated_count": len(forecast_data),
                "cache_hits": cache_hits,
                "api_calls": api_calls,
                "unavailable_count": unavailable
            }
        })

        return WeatherForecastService.get_trip_forecast(trip_id)
    
    @staticmethod
    def get_trip_forecast(trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        forecasts = WeatherForecastService.forecast_repo.get_trip_forecast(trip_id)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_VIEWED",
            "user_id": None,
            "data": {
                "trip_id": trip_id,
                "days": len(forecasts)
            }
        })

        return [
            {
                "date": f.date,
                "temperature": f.temperature,
                "condition": f.condition
            }
            for f in forecasts
        ]
    
    @staticmethod
    def bulk_create_forecast(data_list):

        # 🔐 SECURITY START
        if not data_list:
            raise Exception("No forecast data provided")

        if not isinstance(data_list, list):
            raise ValidationException("data_list must be a list")

        if len(data_list) > 100:
            raise ValidationException("Too many records in bulk create")
        # 🔐 SECURITY END

        result = WeatherForecastService.forecast_repo.bulk_create_forecast(data_list)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_BULK_CREATED",
            "user_id": None,
            "data": {
                "records": len(data_list)
            }
        })

        return result
    

    @staticmethod
    def get_forecast_by_date(trip_id, date):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "date": date}, ["trip_id", "date"])
        # 🔐 SECURITY END

        result = WeatherForecastService.forecast_repo.get_forecast_by_date(trip_id, date)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_FETCHED",
            "user_id": None,
            "data": {
                "trip_id": trip_id,
                "date": str(date),
                "found": bool(result)
            }
        })

        return result
    
    @staticmethod
    def update_forecast(trip_id, date, update_data):

        # 🔐 SECURITY START
        validate_required_fields(
            {"trip_id": trip_id, "date": date, "update_data": update_data},
            ["trip_id", "date", "update_data"]
        )

        if not isinstance(update_data, dict):
            raise ValidationException("Invalid update data")
        # 🔐 SECURITY END

        result = WeatherForecastService.forecast_repo.update_forecast(trip_id, date, update_data)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_UPDATED",
            "user_id": None,
            "data": {
                "trip_id": trip_id,
                "date": str(date),
                "updated_fields": list(update_data.keys())
            }
        })

        return result
    
    @staticmethod
    def delete_trip_forecast(trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        result = WeatherForecastService.forecast_repo.delete_trip_forecast(trip_id)

        event_manager.notify({
            "event_type": "WEATHER_FORECAST_DELETED",
            "user_id": None,
            "data": {
                "trip_id": trip_id
            }
        })

        return result