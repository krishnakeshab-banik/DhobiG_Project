## --------------------- Code Added Below in Third Iteration ----------------------------
from wardrobe.factories.repository_factory import RepositoryFactory
from datetime import datetime


class OrderService:

    order_repo = RepositoryFactory.get_order_repository()

    status_array = ["PLACED", "PICKED_UP", "WASHING", "IRONING", "OUT_FOR_DELIVERY"]

    @staticmethod
    def create_order(user_id, cloth_ids, pickup_date):

        order_data = {
            "user_id": user_id,
            "status": "PLACED",
            "cloth_count": len(cloth_ids),
            "pickup_date": pickup_date,
            "created_at": datetime.now()
        }

        order = OrderService.order_repo.create_order(order_data)

        OrderService.order_repo.create_order_items(order["id"], cloth_ids)

        return order["id"]


    @staticmethod
    def get_user_orders(user_id):

        orders = OrderService.order_repo.find_user_orders(user_id)

        live = None
        past = []

        for order in orders:

            if order["status"] in OrderService.status_array:
                live = order
            else:
                past.append(order)

        return {
            "live_order": live,
            "past_orders": past
        }
