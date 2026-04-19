# import google.generativeai as genai
from google import genai
from django.conf import settings
import os

class GeminiService:

    @staticmethod
    def extract_cloth_metadata(images):

        try:
            client = genai.Client(api_key=settings.GOOGLE_API_KEY)
            model = "gemini-2.0-flash-exp"

            # Prepare images for the API
            image_parts = []
            for image in images:
                if hasattr(image, 'read'):
                    image.seek(0)
                    image_data = image.read()
                    image_parts.append({
                        "mime_type": "image/jpeg",  # Assuming JPEG, could be detected
                        "data": image_data
                    })
                else:
                    # If it's already bytes or a path
                    image_parts.append({
                        "mime_type": "image/jpeg",
                        "data": image
                    })

            prompt = """
            Role: Expert Fashion Analyst & Image Processing AI.

            Task: Analyze the provided images to extract specific clothing attributes and determine if this is actually clothing.

            Output Requirements: Provide the data strictly in valid JSON format. No markdown, no backticks, no preamble.

            First, determine if the image contains clothing/garments. If not, return: {"is_clothing": false, "error": "Not a clothing item"}

            If it is clothing, extract attributes in this JSON schema:
            {
                "is_clothing": true,
                "clothing_type": "string",
                "gender_category": "string",
                "sleeve_type": "string",
                "collar_type": "string",
                "fit_type": "string",
                "primary_color": "string",
                "secondary_colors": ["string"],
                "pattern": "string",
                "texture": "string",
                "brand_name": "string",
                "size": "string",
                "fabric_composition": "string",
                "care_instructions": "string"
            }
            """

            contents = [prompt]
            for img in image_parts:
                contents.append(img)

            response = client.models.generate_content(
                model=model,
                contents=contents
            )

            # Parse the response
            result_text = response.text.strip()
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            result_text = result_text.strip()

            import json
            parsed = json.loads(result_text)

            # Check if it's actually clothing
            if not parsed.get("is_clothing", True):
                raise Exception("Uploaded image is not a clothing item")

            return parsed

        except Exception as e:
            raise Exception(f"Gemini analysis failed: {str(e)}")

