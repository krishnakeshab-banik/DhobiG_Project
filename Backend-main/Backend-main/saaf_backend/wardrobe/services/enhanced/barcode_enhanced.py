from wardrobe.services.barcode_service import BarcodeService
from wardrobe.utils.service_decorators import cache_response
from wardrobe.utils.advanced_concurrency import redis_lock

# =========================
# 🔑 KEYS
# =========================
def barcode_key(image):
    return f"barcode_scan:{hash(str(image))}"

def barcode_lock(image):
    return f"barcode_lock:{hash(str(image))}"


class SuperBarcodeService:

    def __init__(self):
        self.service = BarcodeService()

    # =========================
    # 🔍 SCAN BARCODE (OPTIMIZED)
    # =========================
    @redis_lock(lambda self, image: barcode_lock(image))
    @cache_response(lambda self, image: barcode_key(image), ttl=600)
    def scan_barcode_image(self, image):
        return self.service.scan_barcode_image(image)