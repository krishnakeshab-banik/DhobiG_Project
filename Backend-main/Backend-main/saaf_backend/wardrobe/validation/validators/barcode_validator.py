from wardrobe.validation.pipeline.base_validator import BaseValidator
from wardrobe.services.barcode_service import BarcodeService
from wardrobe.utils.barcode_scanner import BarcodeScanner
from wardrobe.exceptions.custom_exceptions import (
    BarcodeAlreadyExistsException,
    ResourceNotFoundException
)

class BarcodeValidator(BaseValidator):
    def __init__(self):
        super().__init__()
        self.repo = BarcodeService().repo

    def validate(self, data):
        barcode_input = data.get("barcode_input")
        barcode_image = data.get("barcode_image")
        if barcode_input:
            barcode_id = barcode_input
        elif barcode_image:
            barcode_id = BarcodeScanner.scan_barcode(barcode_image)
        else:
            raise ResourceNotFoundException("No barcode provided")
        
        if not barcode_id:
            raise ResourceNotFoundException("Barcode not detected")
        
        if self.repo.find_by_barcode(barcode_id):
            raise BarcodeAlreadyExistsException
        
        data["barcode_id"] = barcode_id

        return self.run_next(data)
