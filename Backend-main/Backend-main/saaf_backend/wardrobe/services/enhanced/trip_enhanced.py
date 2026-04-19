from wardrobe.services.trip_service import TripService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 CACHE KEYS
# =========================
def trip_key(trip_id):
    return f"trip:{trip_id}"

def user_trips_key(user_id):
    return f"user_trips:{user_id}"

def shared_users_key(trip_id):
    return f"trip_shared:{trip_id}"

def trip_lock(trip_id, *args):
    return f"trip_lock:{trip_id}"


class SuperTripService:

    def __init__(self):
        self.service = TripService()

    # =========================
    # 🔒 CREATE TRIP
    # =========================
    @redis_lock(lambda self, user_id, data: f"user_trip_create:{user_id}")
    @atomic_with_lock
    @invalidate_cache(lambda self, user_id, data: user_trips_key(user_id))
    def create_trip(self, user_id, data):
        return self.service.create_trip(user_id, data)

    # =========================
    # ⚡ GET TRIP (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: trip_key(trip_id), ttl=600)
    def get_trip(self, trip_id):
        return self.service.get_trip(trip_id)

    # =========================
    # 🔐 UPDATE TRIP
    # =========================
    @redis_lock(lambda self, trip_id, update_data: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, update_data: trip_key(trip_id))
    def update_trip(self, trip_id, update_data):
        trip = self.service.get_trip(trip_id)
        result = self.service.update_trip(trip_id, update_data)

        # invalidate user trips also
        from django.core.cache import cache
        cache.delete(user_trips_key(trip.user_id))

        return result

    # =========================
    # 🤝 SHARE TRIP
    # =========================
    @redis_lock(lambda self, trip_id, user_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, user_id: shared_users_key(trip_id))
    def share_trip(self, trip_id, user_id):
        return self.service.share_trip(trip_id, user_id)

    # =========================
    # ❌ DELETE TRIP
    # =========================
    @redis_lock(lambda self, trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id: trip_key(trip_id))
    def delete_trip(self, trip_id):
        trip = self.service.get_trip(trip_id)
        result = self.service.delete_trip(trip_id)

        from django.core.cache import cache
        cache.delete(user_trips_key(trip.user_id))

        return result

    # =========================
    # ⚡ USER TRIPS (CACHED)
    # =========================
    @cache_response(lambda self, user_id: user_trips_key(user_id), ttl=300)
    def get_user_trips(self, user_id):
        return self.service.get_user_trips(user_id)

    # =========================
    # ⚡ SHARED USERS (CACHED)
    # =========================
    @cache_response(lambda self, trip_id: shared_users_key(trip_id), ttl=300)
    def get_shared_users(self, trip_id):
        return self.service.get_shared_users(trip_id)

    # =========================
    # 🔐 REMOVE SHARE
    # =========================
    @redis_lock(lambda self, trip_id, user_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda self, trip_id, user_id: shared_users_key(trip_id))
    def remove_shared_user(self, trip_id, user_id):
        return self.service.remove_shared_user(trip_id, user_id)