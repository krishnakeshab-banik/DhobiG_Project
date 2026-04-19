from wardrobe.services.packing_service import PackingService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def packing_key(trip_id):
    return f"packing:{trip_id}"

def summary_key(trip_id):
    return f"packing_summary:{trip_id}"

def trip_lock(trip_id, *args):
    return f"packing_lock:{trip_id}"


class SuperPackingService:

    def __init__(self):
        self.service = PackingService()

    # =========================
    # 🤖 GENERATE PACKING (CRITICAL)
    # =========================
    @redis_lock(lambda self, trip_id, categories: trip_lock(trip_id), timeout=20)
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, categories: packing_key(trip_id))
    def generate_packing(self, trip_id, categories):
        return self.service.generate_packing(trip_id, categories)

    # =========================
    # 📦 GET PACKING (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: packing_key(trip_id), ttl=300)
    def get_packing(self, trip_id):
        return self.service.get_packing(trip_id)

    # =========================
    # ✏️ UPDATE ITEM
    # =========================
    @redis_lock(lambda self, item_id, data: f"packing_item:{item_id}")
    @atomic_with_lock
    def update_item(self, item_id, data):
        item = self.service.get_item(item_id)
        result = self.service.update_item(item_id, data)

        from django.core.cache import cache
        cache.delete(packing_key(item.trip_id))
        cache.delete(summary_key(item.trip_id))

        return result

    # =========================
    # ❌ DELETE ITEM
    # =========================
    @redis_lock(lambda self, item_id: f"packing_item:{item_id}")
    @atomic_with_lock
    def delete_item(self, item_id):
        item = self.service.get_item(item_id)
        result = self.service.delete_item(item_id)

        from django.core.cache import cache
        cache.delete(packing_key(item.trip_id))
        cache.delete(summary_key(item.trip_id))

        return result

    # =========================
    # 🧹 CLEAR PACKING
    # =========================
    @redis_lock(lambda self, trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id: packing_key(trip_id))
    def clear_packing(self, trip_id):
        return self.service.clear_packing(trip_id)

    # =========================
    # ➕ ADD ITEM
    # =========================
    @redis_lock(lambda self, trip_id, data: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, data: packing_key(trip_id))
    def add_item(self, trip_id, data):
        return self.service.add_item(trip_id, data)

    # =========================
    # ⚡ GET SUMMARY (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: summary_key(trip_id), ttl=300)
    def get_summary(self, trip_id):
        return self.service.get_summary(trip_id)

    # =========================
    # 🔍 GET ITEM
    # =========================
    def get_item(self, item_id):
        return self.service.get_item(item_id)