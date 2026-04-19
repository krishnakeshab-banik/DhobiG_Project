from abc import ABC, abstractmethod

class IUserRepository(ABC):

    @abstractmethod
    def create_user(self, user_data):
        pass
    
    @abstractmethod
    def find_by_id(self, user_id):
        pass
    
    @abstractmethod
    def find_by_phone(self, phone):
        pass
    
    @abstractmethod
    def find_by_room(self, room_id):
        pass
    
    @abstractmethod
    def update_user(self, user_id, update_data):
        pass