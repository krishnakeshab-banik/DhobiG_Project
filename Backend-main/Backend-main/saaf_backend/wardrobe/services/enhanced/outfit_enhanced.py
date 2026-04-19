from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.repositories.interfaces.outfit_repository_interface import IOutfitRepository
from wardrobe.repositories.interfaces.itinerary_repository_interface import IItineraryRepository
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    ValidationException
)

class SuperOutfitService:

    def __init__(self):
        self.repo: IOutfitRepository = RepositoryFactory.get_outfit_repository()
        self.cloth_repo = RepositoryFactory.get_cloth_repository()
        self.itinerary_repo: IItineraryRepository = RepositoryFactory.get_itinerary_repository()

    # 👕 ASSIGN OUTFIT TO DAY
    def assign_outfit(self, day_id, cloth_ids):

        # 🔐 SECURITY START
        validate_required_fields({"day_id": day_id, "cloth_ids": cloth_ids}, ["day_id", "cloth_ids"])
        if not isinstance(cloth_ids, list) or len(cloth_ids) == 0:
            raise ValidationException("cloth_ids must be a non-empty list")
        # 🔐 SECURITY END

        day = self.itinerary_repo.find_by_id(day_id)
        if not day:
            raise ResourceNotFoundException("Itinerary Day")

        # 🔐 SECURITY START
        validate_authenticated(day.trip.user_id)
        # 🔐 SECURITY END

        existing = self.repo.find_by_day(day_id)
        if existing:
            raise Exception("Outfit already exists for this day")

        outfit = self.repo.create_outfit({
            "itinerary_day_id": day_id
        })

        for cloth_id in cloth_ids:

            # 🔐 SECURITY START
            validate_required_fields({"cloth_id": cloth_id}, ["cloth_id"])
            # 🔐 SECURITY END

            cloth = self.cloth_repo.find_by_id(cloth_id)
            if not cloth:
                raise ResourceNotFoundException(f"Cloth {cloth_id}")

            self.repo.add_outfit_item(outfit.id, cloth_id)

        event_manager.notify({
            "event_type": "OUTFIT_CREATED",
            "user_id": str(day.trip.user_id),
            "data": {
                "outfit_id": outfit.id,
                "trip_id": day.trip_id,
                "day_id": day_id,
                "items_count": len(cloth_ids)
            }
        })

        return outfit

    # 👀 GET OUTFIT
    def get_outfit(self, day_id):

        # 🔐 SECURITY START
        validate_required_fields({"day_id": day_id}, ["day_id"])
        # 🔐 SECURITY END

        outfit = self.repo.find_by_day(day_id)
        if not outfit:
            raise ResourceNotFoundException("Outfit")

        items = self.repo.get_outfit_items(outfit.id)

        return {
            "outfit_id": outfit.id,
            "items": [
                {
                    "cloth_id": item.cloth_id
                }
                for item in items
            ]
        }

    # ❌ DELETE OUTFIT
    def delete_outfit(self, outfit_id):

        # 🔐 SECURITY START
        validate_required_fields({"outfit_id": outfit_id}, ["outfit_id"])
        # 🔐 SECURITY END

        outfit = self.repo.find_by_id(outfit_id)
        if not outfit:
            raise ResourceNotFoundException("Outfit")

        # 🔐 SECURITY START
        validate_authenticated(outfit.itinerary_day.trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_outfit(outfit_id)

        event_manager.notify({
            "event_type": "OUTFIT_DELETED",
            "user_id": str(outfit.itinerary_day.trip.user_id),
            "data": {
                "outfit_id": outfit_id,
                "trip_id": outfit.itinerary_day.trip_id
            }
        })

        return None
    
    def add_item(self, outfit_id, cloth_id):

        # 🔐 SECURITY START
        validate_required_fields({"outfit_id": outfit_id, "cloth_id": cloth_id}, ["outfit_id", "cloth_id"])
        # 🔐 SECURITY END

        outfit = self.repo.find_by_id(outfit_id)
        if not outfit:
            raise ResourceNotFoundException("Outfit")

        # 🔐 SECURITY START
        validate_authenticated(outfit.itinerary_day.trip.user_id)
        # 🔐 SECURITY END

        cloth = self.cloth_repo.find_by_id(cloth_id)
        if not cloth:
            raise ResourceNotFoundException("Cloth")

        item = self.repo.add_outfit_item(outfit_id, cloth_id)

        event_manager.notify({
            "event_type": "OUTFIT_ITEM_ADDED",
            "user_id": str(outfit.itinerary_day.trip.user_id),
            "data": {
                "outfit_id": outfit_id,
                "cloth_id": cloth_id
            }
        })

        return item
    
    def remove_item(self, outfit_item_id):

        # 🔐 SECURITY START
        validate_required_fields({"outfit_item_id": outfit_item_id}, ["outfit_item_id"])
        # 🔐 SECURITY END

        result = self.repo.remove_outfit_item(outfit_item_id)

        event_manager.notify({
            "event_type": "OUTFIT_ITEM_REMOVED",
            "user_id": None,
            "data": {
                "outfit_item_id": outfit_item_id
            }
        })

        return result
    
    def update_outfit(self, outfit_id, cloth_ids):

        # 🔐 SECURITY START
        validate_required_fields({"outfit_id": outfit_id, "cloth_ids": cloth_ids}, ["outfit_id", "cloth_ids"])
        if not isinstance(cloth_ids, list):
            raise ValidationException("cloth_ids must be a list")
        # 🔐 SECURITY END

        outfit = self.repo.find_by_id(outfit_id)
        if not outfit:
            raise ResourceNotFoundException("Outfit")

        # 🔐 SECURITY START
        validate_authenticated(outfit.itinerary_day.trip.user_id)
        # 🔐 SECURITY END

        items = self.repo.get_outfit_items(outfit_id)
        for i in items:
            self.repo.remove_outfit_item(i.id)

        for cloth_id in cloth_ids:
            self.repo.add_outfit_item(outfit_id, cloth_id)

        updated = self.repo.find_by_id(outfit_id)

        event_manager.notify({
            "event_type": "OUTFIT_UPDATED",
            "user_id": str(outfit.itinerary_day.trip.user_id),
            "data": {
                "outfit_id": outfit_id,
                "items_count": len(cloth_ids)
            }
        })

        return updated
    
    def get_outfit_by_id(self, outfit_id):

        # 🔐 SECURITY START
        validate_required_fields({"outfit_id": outfit_id}, ["outfit_id"])
        # 🔐 SECURITY END

        outfit = self.repo.find_by_id(outfit_id)
        if not outfit:
            raise ResourceNotFoundException("Outfit")

        items = self.repo.get_outfit_items(outfit_id)

        return {
            "outfit_id": outfit.id,
            "items": [{"cloth_id": i.cloth_id} for i in items]
        }
    
    def get_trip_outfits(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        outfits = self.repo.find_by_trip(trip_id)
        return [{"id": o.id} for o in outfits]