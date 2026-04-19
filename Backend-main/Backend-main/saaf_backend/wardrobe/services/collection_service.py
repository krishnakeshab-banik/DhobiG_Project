from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class CollectionService:

    def __init__(self):
        self.repo = RepositoryFactory.get_collection_repository()

    def create_collection(self, user_id, name, items):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "name": name, "items": items},
            ["user_id", "name", "items"]
        )

        validate_string_length(name, "collection name", max_length=255)

        if not isinstance(items, list):
            raise ValidationException("Items must be a list")

        if len(items) > 100:
            raise ValidationException("Too many items in collection")

        for cloth_id in items:
            if not cloth_id:
                raise ValidationException("Invalid cloth_id in items")
        # 🔐 SECURITY END

        # ✅ duplicate check
        if self.repo.collection_exists(user_id, name):
            raise Exception("Collection with this name already exists")

        # ✅ create collection
        collection = self.repo.create_collection(user_id, name)

        # 🔐 SECURITY START (best-effort validation before insert)
        for cloth_id in items:
            validate_required_fields({"cloth_id": cloth_id}, ["cloth_id"])
        # 🔐 SECURITY END

        # ✅ add items
        for cloth_id in items:
            self.repo.add_item(collection, cloth_id)

        # ✅ LOGGING
        event_manager.notify({
            "event_type": "COLLECTION_CREATED",
            "user_id": str(user_id),
            "data": {
                "collection_id": collection.id,
                "name": name,
                "items_count": len(items)
            }
        })

        return collection.id


    def get_collections(self, user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        collections = self.repo.get_user_collections(user_id)

        # ✅ LOGGING
        event_manager.notify({
            "event_type": "COLLECTIONS_VIEWED",
            "user_id": str(user_id),
            "data": {
                "count": len(collections)
            }
        })

        result = []
        for col in collections:
            items = self.repo.get_collection_items(col)

            result.append({
                "id": col.id,
                "name": col.name,
                "items": [
                    {
                        "id": item.cloth.id,
                        "image": item.cloth.compulsory_image_path
                    }
                    for item in items
                ]
            })

        return result