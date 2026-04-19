from wardrobe.services.cloth_service import ClothService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def clothes_key(user_id):
    return f"user_clothes:{user_id}"

def barcode_lock(user_id, barcode_id, images, cloth_type_id):
    return f"cloth_barcode:{barcode_id}"

def cloth_lock(cloth_id, *args):
    return f"cloth:{cloth_id}"


class SuperClothService:

    def __init__(self):
        self.service = ClothService()

    # =========================
    # 📸 REGISTER CLOTH (CRITICAL)
    # =========================
    @redis_lock(lambda self, user_id, barcode_id, images, cloth_type_id: barcode_lock(user_id, barcode_id, images, cloth_type_id), timeout=20)
    @atomic_with_lock
    @invalidate_cache(lambda self, user_id, barcode_id, images, cloth_type_id: clothes_key(user_id))
    def register_cloth(self, user_id, barcode_id, images, cloth_type_id):
        return self.service.register_cloth(user_id, barcode_id, images, cloth_type_id)


    # =========================
    # 👕 GET USER CLOTHES (CACHED)
    # =========================
    @cache_response(lambda self, user_id: clothes_key(user_id), ttl=300)
    def get_user_clothes(self, user_id):
        return self.service.get_user_clothes(user_id)


    # =========================
    # 🔍 GET CLOTH DETAIL
    # =========================
    def get_cloth_detail(self, cloth_id):
        return self.service.get_cloth_detail(cloth_id)


    # =========================
    # ❌ DELETE CLOTH
    # =========================
    @redis_lock(lambda self, cloth_id: cloth_lock(cloth_id))
    @atomic_with_lock
    def delete_cloth(self, cloth_id):

        cloth = self.service.get_cloth_detail(cloth_id)
        result = self.service.delete_cloth(cloth_id)

        from django.core.cache import cache
        if hasattr(cloth, "sso_id"):
            cache.delete(clothes_key(cloth.sso_id))

        return result


    # =========================
    # ✏️ UPDATE CLOTH
    # =========================
    @redis_lock(lambda self, cloth_id, update_data: cloth_lock(cloth_id))
    @atomic_with_lock
    def update_cloth(self, cloth_id, update_data):

        cloth = self.service.get_cloth_detail(cloth_id)
        result = self.service.update_cloth(cloth_id, update_data)

        from django.core.cache import cache
        if hasattr(cloth, "sso_id"):
            cache.delete(clothes_key(cloth.sso_id))

        return result