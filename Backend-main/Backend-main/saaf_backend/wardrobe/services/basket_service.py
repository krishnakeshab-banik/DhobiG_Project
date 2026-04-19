## -------------------------- Code Below Added in Third Iteration --------------------------------
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from datetime import datetime
from wardrobe.factories.repository_factory import RepositoryFactory


class BasketService:
    basket_repo = RepositoryFactory.get_basket_repository()
    cloth_repo = RepositoryFactory.get_cloth_repository()

    @staticmethod
    def create_basket(room_id, owner_user_id):

        basket_data = {
            "room_id": room_id,
            "owner_user_id": owner_user_id,
            "capacity": 30,
            "created_at": datetime.now()
        }

        result = BasketService.basket_repo.create_basket(basket_data)

        basket_data["_id"] = str(result.inserted_id)

        return basket_data

    @staticmethod
    def get_room_baskets(room_id):
        baskets = BasketService.basket_repo.get_room_baskets(room_id)
        result = []
        for basket in baskets:
            basket["_id"] = str(basket["_id"])
            result.append({
                "basket_id": basket["basket_id"],
                "owner_name": basket["owner_name"],
                "capacity": basket["capacity"],
                "current_count": basket["current_count"],
                "pickup_date": basket["pickup_date"]
            })

        return result
    
    @staticmethod
    def add_cloth_to_basket(basket_id, cloth_id, user_id):
        basket = BasketService.basket_repo.get_basket(basket_id)

        if not basket:
            raise ResourceNotFoundException("Basket")
        
        if basket["current_count"] >= basket["capacity"]:
            raise Exception("Basket Full")
        
        BasketService.basket_repo.insert_item({
            "basket_id": basket_id,
            "cloth_id": cloth_id,
            "added_by_user_id": user_id,
            "created_at": datetime.now()
        })

        BasketService.basket_repo.increment_count(basket_id)

        BasketService.cloth_repo.update_status(cloth_id, "BASKET")

        return {
            "message": "Cloth added to Basket"
        }