from wardrobe.validation.pipeline.validation_pipeline import ValidationPipeline

class ClothValidationFacade:
    def __init__(self, model):
        self.pipeline = ValidationPipeline(model)

    def validate_request(self, barcode_input=None, barcode_image=None, images=None):
        data = {
            "barcode_input" : barcode_input,
            "barcode_image" : barcode_image,
            "images": images
        }

        result = self.pipeline.run(data)

        return {
            "barcode_id": result.get("barcode_id"),
            "validation": result.get("validation"),
            "is_valid": result.get("validation") is not None
        }

        