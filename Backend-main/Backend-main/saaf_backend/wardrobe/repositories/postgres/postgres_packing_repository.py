from wardrobe.models.packing_model import PackingItem
from wardrobe.repositories.interfaces.packing_repository_interface import IPackingRepository

class PostgresPackingRepository(IPackingRepository):
    def bulk_create(self, trip_id, items):
        objs = [
            PackingItem(
                trip_id=trip_id,
                name=item.get("name"),
                category=item.get("category"),
                quantity=item.get("quantity", 1),
                is_packed=False
            )
            for item in items
        ]
        return PackingItem.objects.bulk_create(objs)
    
    def find_by_trip(self, trip_id):
        return list(PackingItem.objects.filter(trip_id=trip_id))
    
    def find_by_id(self, item_id):
        return PackingItem.objects.filter(id=item_id).first()
    
    def update_item(self, item_id, data):
        PackingItem.objects.filter(id=item_id).update(**data)
        return self.find_by_id(item_id)
    
    def delete_item(self, item_id):
        return PackingItem.objects.filter(id=item_id).delete()
    
    def delete_by_trip(self, trip_id):
        return PackingItem.objects.filter(trip_id=trip_id).delete()