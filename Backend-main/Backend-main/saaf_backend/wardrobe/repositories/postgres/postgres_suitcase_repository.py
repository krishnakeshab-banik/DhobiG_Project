from wardrobe.models.suitcase_model import SuitcaseItem
from wardrobe.repositories.interfaces.suitcase_repository_interface import ISuitcaseRepository

class PostgresSuitcaseRepository(ISuitcaseRepository):
    
    def create_item(self, data):
        return SuitcaseItem.objects.create(**data)

    def get_layout(self, trip_id):
        return list(SuitcaseItem.objects.filter(trip_id=trip_id))

    def find_by_id(self, item_id):
        return SuitcaseItem.objects.filter(id=item_id).first()

    def update_position(self, item_id, data):
        item = self.find_by_id(item_id)

        x = data.get("x", item.x)   # ✅ fallback
        y = data.get("y", item.y)
        slot = data.get("slot", item.slot)

        SuitcaseItem.objects.filter(id=item_id).update(
            x=x,
            y=y,
            slot=slot
        )
        return self.find_by_id(item_id)

    def delete_item(self, item_id):
        return SuitcaseItem.objects.filter(id=item_id).delete()

    def delete_by_trip(self, trip_id):
        return SuitcaseItem.objects.filter(trip_id=trip_id).delete()