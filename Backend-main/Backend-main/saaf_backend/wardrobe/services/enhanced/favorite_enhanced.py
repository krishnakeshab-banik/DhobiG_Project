from wardrobe.services.favorite_service import FavoriteService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def favorites_key(user_id, type=None):
    return f"favorites:{user_id}:{type}"

def favorite_lock(user_id, cloth_id, type):
    return f"favorite:{user_id}:{cloth_id}:{type}"


class SuperFavoriteService:

    # =========================
    # ⚡ GET FAVORITES (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id, type=None: favorites_key(user_id, type), ttl=300)
    def get_favorites(user_id, type=None):
        return FavoriteService.get_favorites(user_id, type)


    # =========================
    # ❤️ ADD FAVORITE (SAFE)
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, cloth_id, type: favorite_lock(user_id, cloth_id, type))
    @atomic_with_lock
    @invalidate_cache(lambda user_id, cloth_id, type: favorites_key(user_id, type))
    def add_favorite(user_id, cloth_id, type):
        return FavoriteService.add_favorite(user_id, cloth_id, type)


    # =========================
    # ❌ REMOVE FAVORITE
    # =========================
    @staticmethod
    @redis_lock(lambda favorite_id: f"favorite:{favorite_id}")
    @atomic_with_lock
    def remove_favorite(favorite_id):

        # get user_id before delete (for cache invalidation)
        # (safe fallback if repo doesn't return object)
        try:
            fav = FavoriteService.repo.find_by_id(favorite_id)
            user_id = fav.user_id if fav else None
            fav_type = fav.type if fav else None
        except:
            user_id = None
            fav_type = None

        result = FavoriteService.remove_favorite(favorite_id)

        from django.core.cache import cache
        if user_id:
            cache.delete(favorites_key(user_id, fav_type))

        return result