## ------------------ Code Below Added in Fifth Iteration ----------------------
# wardrobe/repositories/postgres/order_repository.py

# wardrobe/repositories/postgres/order_repository.py

from wardrobe.models.order_model import Order
from wardrobe.models.cloth_model import Cloth


class PostgresOrderRepository:

    def create_order(self, order_data):
        clothes = order_data.pop("clothes", [])
        order = Order.objects.create(**order_data)

        if clothes:
            order.clothes.add(*clothes)

        return order


    def create_order_items(self, order_id, items):
        """
        Equivalent to Mongo insert_many(order_items)
        items = list of cloth_ids
        """
        order = Order.objects.filter(id=order_id).first()

        if not order:
            return None

        clothes = Cloth.objects.filter(id__in=items)
        order.clothes.add(*clothes)

        return order


    def find_user_orders(self, user_id):
        return Order.objects.filter(user_id=user_id).prefetch_related("clothes")


    def find_order_items(self, order_id):
        order = Order.objects.filter(id=order_id).first()

        if not order:
            return []

        return order.clothes.all()


    def find_live_order(self, user_id):
        return Order.objects.filter(
            user_id=user_id,
            status__in=["LIVE", "OUT_FOR_DELIVERY", "PROCESSING"]
        ).first()


    def find_past_orders(self, user_id):
        return Order.objects.filter(
            user_id=user_id,
            status="COMPLETED"
        ).order_by("-created_at")