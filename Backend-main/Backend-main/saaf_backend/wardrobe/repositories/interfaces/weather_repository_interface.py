from abc import ABC, abstractmethod

class IWeatherForecastRepository(ABC):

    @abstractmethod
    def bulk_create_forecast(self, data_list):
        pass

    @abstractmethod
    def get_trip_forecast(self, trip_id):
        pass

    @abstractmethod
    def get_forecast_by_date(self, trip_id, date):
        pass

    @abstractmethod
    def update_forecast(self, trip_id, date, data):
        pass

    @abstractmethod
    def delete_trip_forecast(self, trip_id):
        pass