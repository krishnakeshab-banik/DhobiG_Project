from wardrobe.models.favorite_model import Favorite

class PostgresFavoriteRepository:
    @staticmethod
    def get_favorites(user_id, type=None):
        query = Favorite.objects.filter(user_id=user_id)
        if type:
            query = query.filter(type=type)

        return query.select_related('cloth')
    
    @staticmethod
    def add_favorites(user_id, cloth_id, type):
        return Favorite.objects.create(
            user_id=user_id,
            cloth_id=cloth_id,
            type=type
        )
    
    @staticmethod
    def remove_favorite(favorite_id):
        return Favorite.objects.filter(id=favorite_id).delete()
    
    