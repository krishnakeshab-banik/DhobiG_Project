from wardrobe.validation.pipeline.base_validator import BaseValidator
from wardrobe.integrations.factories.ai_factory import AIFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
import json


class GeminiFallbackValidator(BaseValidator):
    def __init__(self):
        super().__init__()
        self.ai_provider = AIFactory.get_ai_provider("gemini")

    def validate(self, data):
        
        if not data.get("ml_failed"):
            return self.run_next(data)
        
        images = data.get("images")
        cloth_image = images.get("cloth_image")

        if not cloth_image:
            raise ResourceNotFoundException("No image for Gemini")

        try:
            # Use GeminiService directly instead of AI provider
            from wardrobe.integrations.gemini_service import GeminiService
            response = GeminiService.extract_cloth_metadata([cloth_image])

            data["validation"] = {
                "method": "gemini",
                "data" : response
            }
        
        except Exception as e:
            if "clothing item" in str(e):
                raise e  # Re-raise clothing validation errors
            # If Gemini fails for other reasons, just set validation to pass
            # This allows the image to proceed even if Gemini API fails
            data["validation"] = {
                "method": "fallback",
                "data": {"is_clothing": True, "error": f"Gemini failed: {str(e)}"}
            }

        return self.run_next(data)
    
    