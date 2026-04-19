from wardrobe.services.user_service import UserService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 CACHE KEYS
# =========================
def profile_key(user_id):
    return f"user_profile:{user_id}"

def roommates_key(room_id):
    return f"roommates:{room_id}"

def user_lock(name, phone, room_id):
    return f"user_create:{phone}"  # prevent duplicate users


# =========================
# 🚀 SUPER SERVICE
# =========================
class SuperUserService:

    # =========================
    # 🔒 CREATE USER (SAFE)
    # =========================
    @staticmethod
    @redis_lock(lambda name, phone, room_id, email, bed_number: user_lock(name, phone, room_id, email, bed_number))
    @atomic_with_lock
    @invalidate_cache(lambda name, phone, room_id, email, bed_number: roommates_key(room_id))
    def create_user(name, phone, room_id, email, bed_number):
        return UserService.create_user(name, phone, room_id, email, bed_number)


    # =========================
    # ⚡ GET PROFILE (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: profile_key(user_id), ttl=600)
    def get_user_profile(user_id):
        return UserService.get_user_profile(user_id)


    # =========================
    # ⚡ GET ROOMMATES (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda room_id: roommates_key(room_id), ttl=300)
    def get_roommates(room_id):
        return UserService.get_roommates(room_id)