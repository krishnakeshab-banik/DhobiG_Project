from abc import ABC, abstractmethod

class ICollectionRepository(ABC):

    @abstractmethod
    def create_collection(self, user_id, name):
        pass

    @abstractmethod
    def collection_exists(self, user_id, name):
        pass

    @abstractmethod
    def add_item(self, collection, cloth_id):
        pass

    @abstractmethod
    def get_user_collections(self, user_id):
        pass

    @abstractmethod
    def get_collection_items(self, collection):
        pass