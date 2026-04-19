from wardrobe.models.outfit_model import Outfit, OutfitItem
from wardrobe.repositories.interfaces.outfit_repository_interface import IOutfitRepository

class PostgresOutfitRepository(IOutfitRepository):

    def create_outfit(self, data):
        return Outfit.objects.create(**data)
    
    def find_by_id(self, outfit_id):
        return Outfit.objects.filter(id=outfit_id).first()
    
    def find_by_day(self, day_id):
        return Outfit.objects.filter(itinerary_day_id=day_id).first()
    
    def add_outfit_item(self, outfit_id, cloth_id):
        return OutfitItem.objects.create(
            outfit_id=outfit_id, cloth_id=cloth_id
        )
    
    def get_outfit_items(self, outfit_id):
        return list(OutfitItem.objects.filter(outfit_id=outfit_id))
    
    def delete_outfit(self, outfit_id):
        return Outfit.objects.filter(id=outfit_id).delete()
    
    def remove_outfit_item(self, outfit_item_id):
        return OutfitItem.objects.filter(id=outfit_item_id).delete()
    
    def find_by_trip(self, trip_id):
        return list(Outfit.objects.filter(itinerary_day__trip_id=trip_id))