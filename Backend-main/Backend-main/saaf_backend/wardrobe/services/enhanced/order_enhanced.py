from wardrobe.services.order_service import OrderService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def user_orders_key(user_id):
    return f"user_orders:{user_id}"

def order_lock(user_id, cloth_ids, pickup_date):
    return f"order_create:{user_id}"


class SuperOrderService:

    # =========================
    # 🧾 CREATE ORDER (CRITICAL)
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, cloth_ids, pickup_date: order_lock(user_id, cloth_ids, pickup_date))
    @atomic_with_lock
    @invalidate_cache(lambda user_id, cloth_ids, pickup_date: user_orders_key(user_id))
    def create_order(user_id, cloth_ids, pickup_date):
        return OrderService.create_order(user_id, cloth_ids, pickup_date)


    # =========================
    # ⚡ GET USER ORDERS (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: user_orders_key(user_id), ttl=300)
    def get_user_orders(user_id):
        return OrderService.get_user_orders(user_id)