from abc import ABC, abstractmethod

class WeatherProvider(ABC):

    @abstractmethod
    def get_weather(self, location, date):
        pass