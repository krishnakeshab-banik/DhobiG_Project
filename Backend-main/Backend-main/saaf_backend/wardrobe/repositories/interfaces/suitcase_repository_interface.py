from abc import ABC, abstractmethod

class ISuitcaseRepository(ABC):

    @abstractmethod
    def create_item(self, data):
        pass

    @abstractmethod
    def get_layout(self, trip_id):
        pass

    @abstractmethod
    def find_by_id(self, item_id):
        pass

    @abstractmethod
    def update_position(self, item_id, data):
        pass

    @abstractmethod
    def delete_item(self, item_id):
        pass
    
    @abstractmethod
    def delete_by_trip(self, trip_id):
        pass