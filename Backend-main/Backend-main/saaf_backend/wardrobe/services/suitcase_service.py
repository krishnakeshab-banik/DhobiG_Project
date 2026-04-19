from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.repositories.interfaces.suitcase_repository_interface import ISuitcaseRepository
from wardrobe.repositories.interfaces.packing_repository_interface import IPackingRepository
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class SuitcaseService:

    def __init__(self):
        self.repo: ISuitcaseRepository = RepositoryFactory.get_suitcase_repository()
        self.packing_repo: IPackingRepository = RepositoryFactory.get_packing_repository()

    # 🧳 GET LAYOUT
    def get_layout(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        return self.repo.get_layout(trip_id)

    # 📍 PLACE ITEM
    def place_item(self, item_id, data):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id, "data": data}, ["item_id", "data"])
        if not isinstance(data, dict):
            raise ValidationException("Invalid data format")

        if "slot" in data:
            validate_string_length(data.get("slot"), "slot", max_length=50)
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Suitcase Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        layout = self.repo.get_layout(item.trip_id)
        for existing in layout:
            if existing.slot == data.get("slot") and existing.id != item_id:
                raise Exception("Slot already occupied")

        updated_item = self.repo.update_position(item_id, data)

        event_manager.notify({
            "event_type": "SUITCASE_ITEM_PLACED",
            "user_id": str(item.trip.user_id),
            "data": {
                "trip_id": item.trip_id,
                "item_id": item_id,
                "slot": data.get("slot"),
                "x": data.get("x"),
                "y": data.get("y")
            }
        })

        return updated_item

    # ➕ ADD ITEM TO SUITCASE
    def add_item(self, trip_id, packing_item_id):

        # 🔐 SECURITY START
        validate_required_fields(
            {"trip_id": trip_id, "packing_item_id": packing_item_id},
            ["trip_id", "packing_item_id"]
        )
        # 🔐 SECURITY END

        packing_item = self.packing_repo.find_by_id(packing_item_id)
        if not packing_item:
            raise ResourceNotFoundException("Packing Item")

        # 🔐 SECURITY START
        validate_authenticated(packing_item.trip.user_id)
        # 🔐 SECURITY END

        item = self.repo.create_item({
            "trip_id": trip_id,
            "packing_item_id": packing_item_id,
            "x": 0,
            "y": 0,
            "slot": "UNASSIGNED"
        })

        event_manager.notify({
            "event_type": "SUITCASE_ITEM_ADDED",
            "user_id": str(packing_item.trip.user_id),
            "data": {
                "trip_id": trip_id,
                "packing_item_id": packing_item_id,
                "item_id": item.id
            }
        })

        return item

    # ❌ REMOVE ITEM
    def remove_item(self, item_id):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id}, ["item_id"])
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Suitcase Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_item(item_id)

        event_manager.notify({
            "event_type": "SUITCASE_ITEM_REMOVED",
            "user_id": str(item.trip.user_id),
            "data": {
                "trip_id": item.trip_id,
                "item_id": item_id
            }
        })

        return None
    
    def clear_suitcase(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        layout = self.repo.get_layout(trip_id)

        # 🔐 SECURITY START
        if layout:
            validate_authenticated(layout[0].trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_by_trip(trip_id)

        layout = self.repo.get_layout(trip_id)
        user_id = str(layout[0].trip.user_id) if layout else None

        event_manager.notify({
            "event_type": "SUITCASE_CLEARED",
            "user_id": user_id,
            "data": {
                "trip_id": trip_id
            }
        })

        return {
            "message": "Suitcase cleared"
        }
    
    def get_item(self, item_id):

        # 🔐 SECURITY START
        validate_required_fields({"item_id": item_id}, ["item_id"])
        # 🔐 SECURITY END

        item = self.repo.find_by_id(item_id)
        if not item:
            raise ResourceNotFoundException("Suitcase Item")

        # 🔐 SECURITY START
        validate_authenticated(item.trip.user_id)
        # 🔐 SECURITY END

        return item
    
    def bulk_update(self, items):

        # 🔐 SECURITY START
        if not isinstance(items, list):
            raise ValidationException("Items must be a list")

        for data in items:
            if not isinstance(data, dict) or "id" not in data:
                raise ValidationException("Invalid bulk update format")
        # 🔐 SECURITY END

        updated_items = []

        for data in items:
            item_id = data.get("id")
            updated_items.append(self.place_item(item_id, data))

        if updated_items:
            trip_id = updated_items[0].trip_id
            user_id = str(updated_items[0].trip.user_id)

            event_manager.notify({
                "event_type": "SUITCASE_BULK_UPDATED",
                "user_id": user_id,
                "data": {
                    "trip_id": trip_id,
                    "count": len(updated_items)
                }
            })

        return updated_items
    
    def auto_arrange(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        layout = self.repo.get_layout(trip_id)

        # 🔐 SECURITY START
        if layout:
            validate_authenticated(layout[0].trip.user_id)
        # 🔐 SECURITY END

        x, y = 0, 0
        for item in layout:
            self.repo.update_position(item.id, {
                "x": x,
                "y": y,
                "slot": f"SLOT_{x}_{y}"
            })
            x += 1
            if x > 4:
                x = 0
                y += 1

        layout = self.repo.get_layout(trip_id)
        user_id = str(layout[0].trip.user_id) if layout else None

        event_manager.notify({
            "event_type": "SUITCASE_AUTO_ARRANGED",
            "user_id": user_id,
            "data": {
                "trip_id": trip_id,
                "items_count": len(layout)
            }
        })

        return layout