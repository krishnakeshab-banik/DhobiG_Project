from abc import ABC, abstractmethod

class ITripRepository(ABC):

    @abstractmethod
    def create_trip(self, data):
        pass

    @abstractmethod
    def find_by_id(self, trip_id):
        pass

    @abstractmethod
    def update_trip(self, trip_id, update_data):
        pass
    
    @abstractmethod
    def delete_trip(self, trip_id):
        pass
    
    @abstractmethod
    def find_by_user(self, user_id):
        pass
    
    @abstractmethod
    def create_share(self, trip_id, user_id):
        pass
    
    @abstractmethod
    def get_shared_users(self, trip_id):
        pass