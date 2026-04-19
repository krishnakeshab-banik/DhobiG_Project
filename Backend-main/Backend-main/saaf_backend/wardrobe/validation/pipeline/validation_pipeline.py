from wardrobe.validation.validators.barcode_validator import BarcodeValidator
from wardrobe.validation.validators.ml_validator import MLClothValidator
from wardrobe.validation.validators.gemini_validator import GeminiFallbackValidator

class ValidationPipeline:
    def __init__(self, model):
        self.barcode = BarcodeValidator()
        self.ml = MLClothValidator(model)
        self.gemini = GeminiFallbackValidator()

        self.barcode.set_next(self.ml).set_next(self.gemini)

    def run(self, data):
        return self.barcode.validate(data)