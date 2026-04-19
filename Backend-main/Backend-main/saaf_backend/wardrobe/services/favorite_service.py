import datetime
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class FavoriteService:
    repo = RepositoryFactory.get_favorite_repository()

    @staticmethod
    def get_favorites(user_id, type=None):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        if type is not None:
            validate_string_length(type, "type", max_length=50)
        # 🔐 SECURITY END

        fav = FavoriteService.repo.get_favorites(user_id, type)

        event_manager.notify({
            "event_type": "FAVORITES_VIEWED",
            "user_id": str(user_id),
            "data": {
                "type": type,
                "count": len(fav)
            }
        })

        return [
            {
                "id": f.id,
                "type": f.type,
                "item": {
                    "id": f.cloth.id,
                    "image": f.cloth.compulsory_image_path,
                    "category": f.cloth.cloth_type.name
                }
            }
            for f in fav
        ]
    
    @staticmethod
    def add_favorite(user_id, cloth_id, type):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "cloth_id": cloth_id, "type": type},
            ["user_id", "cloth_id", "type"]
        )

        validate_string_length(type, "type", max_length=50)
        # 🔐 SECURITY END

        valid_types = ['clothing', 'outfits', 'moodboards', 'wishlist']
        if type not in valid_types:
            raise ValueError("Invalid type")
        
        # 🔐 SECURITY START (basic cloth_id validation)
        if not cloth_id:
            raise ValidationException("Invalid cloth_id")
        # 🔐 SECURITY END

        fav = FavoriteService.repo.add_favorites(user_id, cloth_id, type)

        event_manager.notify({
            "event_type": "FAVORITE_ADDED",
            "user_id": str(user_id),
            "data": {
                "favorite_id": fav.id,
                "cloth_id": cloth_id,
                "type": type
            }
        })

        return {
            "id": fav.id,
            "type": fav.type,
            "cloth_id": fav.cloth.id
        }
    
    @staticmethod
    def remove_favorite(favorite_id):

        # 🔐 SECURITY START
        validate_required_fields({"favorite_id": favorite_id}, ["favorite_id"])
        # 🔐 SECURITY END

        FavoriteService.repo.remove_favorite(favorite_id)

        event_manager.notify({
            "event_type": "FAVORITE_REMOVED",
            "user_id": None,
            "data": {
                "favorite_id": favorite_id
            }
        })

        return {
            "message": "Favorite removed successfully"
        }