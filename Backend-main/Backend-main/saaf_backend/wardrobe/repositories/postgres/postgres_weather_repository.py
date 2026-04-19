from wardrobe.models.weather_model import WeatherForecast
from wardrobe.repositories.interfaces.weather_repository_interface import IWeatherForecastRepository

class PostgresWeatherForecastRepository(IWeatherForecastRepository):

    def bulk_create_forecast(self, data_list):
        """
        data_list = [
            {
                "trip_id": 1,
                "date": "2026-04-01",
                "temperature": 30,
                "condition": "Sunny"
            }
        ]
        """
        objects = [WeatherForecast(**data) for data in data_list]
        return WeatherForecast.objects.bulk_create(objects)
    
    def get_trip_forecast(self, trip_id):
        return WeatherForecast.objects.filter(trip_id=trip_id).order_by("date")
    
    def get_forecast_by_date(self, trip_id, date):
        return WeatherForecast.objects.filter(
            trip_id=trip_id,
            date=date
        ).first()
    
    def update_forecast(self, trip_id, date, data):
        WeatherForecast.objects.filter(
            trip_id=trip_id,
            date=date
        ).update(**data)

        return self.get_forecast_by_date(trip_id, date)
    
    def delete_trip_forecast(self, trip_id):
        return WeatherForecast.objects.filter(trip_id=trip_id).delete()
    

    