from wardrobe.services.suitcase_service import SuitcaseService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def layout_key(trip_id):
    return f"suitcase_layout:{trip_id}"

def trip_lock(trip_id, *args):
    return f"suitcase_lock:{trip_id}"


class SuperSuitcaseService:

    def __init__(self):
        self.service = SuitcaseService()

    # =========================
    # ⚡ GET LAYOUT (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: layout_key(trip_id), ttl=300)
    def get_layout(self, trip_id):
        return self.service.get_layout(trip_id)

    # =========================
    # 🔒 PLACE ITEM (CRITICAL FIX)
    # =========================
    @redis_lock(lambda self, item_id, data: f"trip:{data.get('trip_id', 'unknown')}")
    @atomic_with_lock
    @invalidate_cache(lambda self, item_id, data: layout_key(data.get("trip_id")))
    def place_item(self, item_id, data):
        return self.service.place_item(item_id, data)

    # =========================
    # ➕ ADD ITEM
    # =========================
    @redis_lock(lambda self, trip_id, packing_item_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, packing_item_id: layout_key(trip_id))
    def add_item(self, trip_id, packing_item_id):
        return self.service.add_item(trip_id, packing_item_id)

    # =========================
    # ❌ REMOVE ITEM
    # =========================
    @redis_lock(lambda self, item_id: f"item_lock:{item_id}")
    @atomic_with_lock
    def remove_item(self, item_id):
        item = self.service.get_item(item_id)
        result = self.service.remove_item(item_id)

        from django.core.cache import cache
        cache.delete(layout_key(item.trip_id))

        return result

    # =========================
    # 🔥 BULK UPDATE (CRITICAL)
    # =========================
    @redis_lock(lambda self, items: f"bulk_trip:{items[0].get('trip_id') if items else 'unknown'}")
    @atomic_with_lock
    def bulk_update(self, items):
        result = self.service.bulk_update(items)

        if result:
            from django.core.cache import cache
            cache.delete(layout_key(result[0].trip_id))

        return result

    # =========================
    # 🧹 CLEAR SUITCASE
    # =========================
    @redis_lock(lambda self, trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id: layout_key(trip_id))
    def clear_suitcase(self, trip_id):
        return self.service.clear_suitcase(trip_id)

    # =========================
    # 🤖 AUTO ARRANGE (CRITICAL)
    # =========================
    @redis_lock(lambda self, trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id: layout_key(trip_id))
    def auto_arrange(self, trip_id):
        return self.service.auto_arrange(trip_id)

    # =========================
    # 🔍 GET ITEM
    # =========================
    def get_item(self, item_id):
        return self.service.get_item(item_id)