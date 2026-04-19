from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.integrations.factories.ai_factory import AIFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.repositories.interfaces.packing_repository_interface import IPackingRepository
from wardrobe.repositories.interfaces.trip_repository_interface import ITripRepository
from wardrobe.integrations.ai_strategies.gemini_strategy import GeminiStrategy
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class PackingService:

    def __init__(self):
        self.repo: IPackingRepository = RepositoryFactory.get_packing_repository()
        self.trip_repo: ITripRepository = RepositoryFactory.get_trip_repository()
        self.ai: GeminiStrategy = AIFactory.get_ai_provider("gemini")

    # 🤖 GENERATE PACKING LIST
    def generate_packing(self, trip_id, categories):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])

        if not isinstance(categories, list):
            raise ValidationException("Categories must be a list")

        if len(categories) > 20:
            raise ValidationException("Too many categories")

        for c in categories:
            validate_string_length(c, "category", max_length=50)
        # 🔐 SECURITY END

        trip = self.trip_repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        items = self.ai.generate_packing_list({
            "destination": trip.destination,
            "start_date": str(trip.start_date),
            "end_date": str(trip.end_date),
            "categories": categories
        })

        self.repo.delete_by_trip(trip_id)

        created_items = self.repo.bulk_create(trip_id, items)

        event_manager.notify({
            "event_type": "PACKING_GENERATED",
            "user_id": str(trip.user_id),
            "data": {
                "trip_id": trip_id,
                "destination": trip.destination,
                "items_generated": len(created_items),
                "categories": categories
            }
        })

        return created_items

    # 📦 GET PACKING LIST
    def get_packing(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        return self.repo.find_by_trip(trip_id)

    # ✏️ UPDATE ITEM
    def update_item(self, item_id, data):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id, "data": data}, ["item_id", "data"])
        if not isinstance(data, dict):
            raise ValidationException("Invalid data format")
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Packing Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        if "quantity" in data and data["quantity"] < 0:
            raise Exception("Quantity cannot be negative")

        updated_item = self.repo.update_item(item_id, data)

        event_manager.notify({
            "event_type": "PACKING_ITEM_UPDATED",
            "user_id": str(item.trip.user_id),
            "data": {
                "trip_id": item.trip_id,
                "item_id": item_id,
                "updated_fields": list(data.keys())
            }
        })

        return updated_item
    
    def delete_item(self, item_id):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id}, ["item_id"])
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Packing Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_item(item_id)

        event_manager.notify({
            "event_type": "PACKING_ITEM_DELETED",
            "user_id": str(item.trip.user_id),
            "data": {
                "trip_id": item.trip_id,
                "item_id": item_id
            }
        })

        return {
            "message": "Item deleted"
        }
    
    def clear_packing(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        items = self.repo.find_by_trip(trip_id)

        # 🔐 SECURITY START
        if items:
            validate_authenticated(items[0].trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_by_trip(trip_id)

        items = self.repo.find_by_trip(trip_id)
        user_id = str(items[0].trip.user_id) if items else None

        event_manager.notify({
            "event_type": "PACKING_CLEARED",
            "user_id": user_id,
            "data": {
                "trip_id": trip_id
            }
        })

        return {
            "message": "Packing cleared"
        }
    
    def add_item(self, trip_id, data):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "data": data}, ["trip_id", "data"])
        if not isinstance(data, dict):
            raise ValidationException("Invalid item data")

        if "name" in data:
            validate_string_length(data.get("name"), "name", max_length=255)
        # 🔐 SECURITY END

        trip = self.trip_repo.find_by_id(trip_id)

        # 🔐 SECURITY START
        if trip:
            validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        item = self.repo.bulk_create(trip_id, [data])[0]

        event_manager.notify({
            "event_type": "PACKING_ITEM_ADDED",
            "user_id": str(trip.user_id) if trip else None,
            "data": {
                "trip_id": trip_id,
                "item_id": item.id,
                "name": data.get("name")
            }
        })

        return item
    
    def get_item(self, item_id):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id}, ["item_id"])
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Packing Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        return item
    
    def get_summary(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        items = self.repo.find_by_trip(trip_id)

        # 🔐 SECURITY START
        if items:
            validate_authenticated(items[0].trip.user_id)
        # 🔐 SECURITY END

        total = len(items)
        packed = sum(1 for i in items if i.is_packed)

        user_id = str(items[0].trip.user_id) if items else None

        event_manager.notify({
            "event_type": "PACKING_SUMMARY_VIEWED",
            "user_id": user_id,
            "data": {
                "trip_id": trip_id,
                "total": total,
                "packed": packed
            }
        })

        return {
            "total": total,
            "packed": packed,
            "remaining": total - packed
        }