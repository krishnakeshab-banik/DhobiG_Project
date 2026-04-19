from wardrobe.services.collection_service import CollectionService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def collections_key(user_id):
    return f"collections:{user_id}"

def collection_lock(user_id, name, items):
    return f"collection:{user_id}:{name}"


class SuperCollectionService:

    def __init__(self):
        self.service = CollectionService()

    # =========================
    # 📦 CREATE COLLECTION (CRITICAL)
    # =========================
    @redis_lock(lambda self, user_id, name, items: collection_lock(user_id, name, items))
    @atomic_with_lock
    @invalidate_cache(lambda self, user_id, name, items: collections_key(user_id))
    def create_collection(self, user_id, name, items):
        return self.service.create_collection(user_id, name, items)


    # =========================
    # ⚡ GET COLLECTIONS (CACHED)
    # =========================
    @cache_response(lambda self, user_id: collections_key(user_id), ttl=300)
    def get_collections(self, user_id):
        return self.service.get_collections(user_id)