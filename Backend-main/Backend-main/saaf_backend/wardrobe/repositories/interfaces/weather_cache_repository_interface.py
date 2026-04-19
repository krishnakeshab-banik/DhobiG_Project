from abc import ABC, abstractmethod

class IWeatherCacheRepository(ABC):

    @abstractmethod
    def get_cached_weather(self, location, date):
        pass

    @abstractmethod
    def save_weather(self, data):
        pass