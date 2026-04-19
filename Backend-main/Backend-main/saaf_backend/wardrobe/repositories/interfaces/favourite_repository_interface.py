from abc import ABC, abstractmethod
class IFavouriteRepository(ABC):
    @abstractmethod
    def get_favorites(self, user_id, type=None):
        pass

    @abstractmethod
    def add_favorite(self, user_id, cloth_id, type):
        pass

    @abstractmethod
    def remove_favorite(self, favorite_id):
        pass