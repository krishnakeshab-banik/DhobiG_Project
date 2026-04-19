from abc import ABC, abstractmethod

class IOrderRepository(ABC):

    @abstractmethod
    def create_order(self, order_data):
        pass

    @abstractmethod
    def create_order_items(self, items):
        pass

    @abstractmethod
    def find_user_orders(self, user_id):
        pass

    @abstractmethod
    def find_order_items(self, order_id):
        pass
    
    @abstractmethod
    def find_live_order(self, user_id):
        pass

    @abstractmethod
    def find_past_orders(self, order_id):
        pass
