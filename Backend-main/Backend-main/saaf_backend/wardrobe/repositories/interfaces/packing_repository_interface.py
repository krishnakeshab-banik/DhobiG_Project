from abc import ABC, abstractmethod

class IPackingRepository(ABC):

    @abstractmethod
    def bulk_create(self, trip_id, items):
        pass

    @abstractmethod
    def find_by_trip(self, trip_id):
        pass

    @abstractmethod
    def update_item(self, item_id, data):
        pass
    
    @abstractmethod
    def find_by_id(self, item_id):
        pass
    
    @abstractmethod
    def delete_item(self, item_id):
        pass
    
    @abstractmethod
    def delete_by_trip(self, trip_id):
        pass