from abc import ABC, abstractmethod
class IItineraryRepository(ABC):
    @abstractmethod
    def create_day(self, data):
        pass

    @abstractmethod
    def find_by_trip(self, trip_id):
        pass

    @abstractmethod
    def find_by_id(self, day_id):
        pass

    @abstractmethod
    def update_day(self, day_id, data):
        pass

    @abstractmethod
    def delete_day(self, day_id):
        pass

    @abstractmethod
    def find_by_date(self, trip_id, date):
        pass