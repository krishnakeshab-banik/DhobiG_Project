## ------------- Code Below Added in Fifth Iteration ----------------------

# wardrobe/repositories/postgres/basket_repository.py
from django.db.models import F
from wardrobe.models.basket_model import Basket

class PostgresBasketRepository:

    def create_basket(self, basket_data):
        return Basket.objects.create(**basket_data)

    def get_room_baskets(self, room_id):
        return Basket.objects.filter(room_id=room_id)

    def get_basket(self, basket_id):
        return Basket.objects.filter(id=basket_id).first()
    
    def insert_item(self, item_data):
        return Basket.objects.create(**item_data)

    def increment_count(self, basket_id):
        return Basket.objects.filter(
            id=basket_id
        ).update(
            current_count=F("current_count") + 1
        )

    def get_basket_items(self, basket_id, room_id):
        return Basket.objects.filter(room_id=room_id).filter(basket_id=basket_id)