from abc import ABC, abstractmethod

class IOutfitRepository(ABC):

    @abstractmethod
    def create_outfit(self, data):
        pass

    @abstractmethod
    def add_outfit_item(self, outfit_id, cloth_id):
        pass

    @abstractmethod
    def get_outfit_items(self, outfit_id):
        pass
    
    @abstractmethod
    def find_by_id(self, outfit_id):
        pass
    
    @abstractmethod
    def find_by_day(self, day_id):
        pass
    
    @abstractmethod
    def delete_outfit(self, outfit_id):
        pass
    
    @abstractmethod
    def remove_outfit_item(self, outfit_item_id):
        pass