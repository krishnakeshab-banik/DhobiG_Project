from wardrobe.services.itinerary_service import ItineraryService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def trip_days_key(trip_id):
    return f"itinerary_days:{trip_id}"

def day_key(day_id):
    return f"itinerary_day:{day_id}"

def trip_lock(trip_id, *args):
    return f"itinerary_lock:{trip_id}"


class SuperItineraryService:

    def __init__(self):
        self.service = ItineraryService()

    # =========================
    # 🗓️ ADD DAY (CRITICAL)
    # =========================
    @redis_lock(lambda self, trip_id, data: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, data: trip_days_key(trip_id))
    def add_day(self, trip_id, data):
        return self.service.add_day(trip_id, data)

    # =========================
    # 📅 GET ALL DAYS (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: trip_days_key(trip_id), ttl=300)
    def get_trip_days(self, trip_id):
        return self.service.get_trip_days(trip_id)

    # =========================
    # 🔍 GET DAY (CACHED)
    # =========================
    @cache_response(lambda self, day_id: day_key(day_id), ttl=300)
    def get_day(self, day_id):
        return self.service.get_day(day_id)

    # =========================
    # ✏️ UPDATE DAY
    # =========================
    @redis_lock(lambda self, day_id, update_data: f"day_lock:{day_id}")
    @atomic_with_lock
    def update_day(self, day_id, update_data):
        day = self.service.get_day(day_id)
        result = self.service.update_day(day_id, update_data)

        from django.core.cache import cache
        cache.delete(day_key(day_id))
        cache.delete(trip_days_key(day.trip_id))

        return result

    # =========================
    # ❌ DELETE DAY
    # =========================
    @redis_lock(lambda self, day_id: f"day_lock:{day_id}")
    @atomic_with_lock
    def delete_day(self, day_id):
        day = self.service.get_day(day_id)
        result = self.service.delete_day(day_id)

        from django.core.cache import cache
        cache.delete(day_key(day_id))
        cache.delete(trip_days_key(day.trip_id))

        return result

    # =========================
    # 🔄 REORDER DAYS (CRITICAL)
    # =========================
    @redis_lock(lambda self, trip_id, order: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, order: trip_days_key(trip_id))
    def reorder_days(self, trip_id, order):
        return self.service.reorder_days(trip_id, order)

    # =========================
    # 🧹 CLEAR ITINERARY (CRITICAL)
    # =========================
    @redis_lock(lambda self, trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id: trip_days_key(trip_id))
    def clear_itinerary(self, trip_id):
        return self.service.clear_itinerary(trip_id)