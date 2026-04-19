## ---------------------------- Code Below Added in Second Iteration ------------------------------
from wardrobe.utils.barcode_scanner import BarcodeScanner
from wardrobe.exceptions.custom_exceptions import (
    BarcodeAlreadyExistsException,
    ResourceNotFoundException
)
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager


class BarcodeService:

    def __init__(self):
        self.repo = RepositoryFactory.get_cloth_repository()
        self.event_manager = event_manager

    def scan_barcode_image(self, image):

        barcode_id = BarcodeScanner.scan_barcode(image)

        if not barcode_id:
            raise ResourceNotFoundException("Barcode not detected")

        # Check duplicate
        existing = self.repo.find_by_barcode(barcode_id)
        if existing:
            raise BarcodeAlreadyExistsException

        # ✅ EVENT LOGGING
        event = {
            "event_type": "barcode_scanned",
            "sso_id": None,  # not available yet
            "data": {
                "barcode_id": barcode_id
            }
        }

        self.event_manager.notify(event)

        return {
            "barcode_id": barcode_id
        }