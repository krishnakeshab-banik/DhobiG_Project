from abc import ABC, abstractmethod

class IBasketRepository(ABC):

    @abstractmethod
    def create_basket(self, basket_data):
        pass

    @abstractmethod
    def get_room_baskets(self, room_id):
        pass
    
    @abstractmethod
    def get_basket(self, basket_id):
        pass
    
    @abstractmethod
    def insert_item(self, item_data):
        pass
    
    @abstractmethod
    def increment_count(self, basket_id):
        pass
    
    @abstractmethod
    def get_basket_items(self, basket_id):
        pass