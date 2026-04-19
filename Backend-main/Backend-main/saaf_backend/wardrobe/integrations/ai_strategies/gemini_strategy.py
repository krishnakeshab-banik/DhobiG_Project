from wardrobe.integrations.ai_interfaces.ai_provider import AIProvider
from google import genai
from django.conf import settings
import json

class GeminiStrategy(AIProvider):
    def _model_candidates(self):
        configured = getattr(settings, 'GOOGLE_MODEL_NAME', 'gemini-2.5-flash')
        return [configured, 'gemini-2.5-flash', 'gemini-2.0-flash', 'gemini-2.0-mini']

    def _clean_text(self, text):
        return text.replace('```json', '').replace('```', '').strip()

    def _generate_content(self, contents):
        client = genai.Client(api_key=settings.GOOGLE_API_KEY)
        last_exception = None

        for model in self._model_candidates():
            try:
                return client.models.generate_content(model=model, contents=contents)
            except Exception as exc:
                last_exception = exc
                message = str(exc).lower()
                if any(term in message for term in ['quota', 'resource_exhausted', 'not found', 'not supported', 'unsupported']):
                    continue
                raise

        if last_exception:
            raise last_exception
        raise RuntimeError('Gemini generation failed with no usable model.')

    def extract_metadata(self, image_paths):
        prompt = """
        Role: Expert Fashion Analyst & Image Processing AI.
        Task: Analyze the uploaded images and extract clothing attributes, barcode text, brand information, fabric, care instructions, and practical outfit metadata.
        Use only the visible evidence in the images. Do not hallucinate details.

        Image 1: Full view of the garment.
        Image 2: Barcode image.
        Image 3: Clothing tag.
        Image 4: Washing/care label.

        Return only valid JSON, with no markdown or explanatory text.
        If an attribute cannot be determined, return null.

        JSON Schema:
        {
          "name": "string",
          "category": "string",
          "clothing_type": "string",
          "brand_name": "string",
          "barcode_id": "string",
          "color": "string",
          "primary_color": [0, 0, 0],
          "secondary_colors": ["string"],
          "fabric": "string",
          "size": "string",
          "pattern": "string",
          "texture": "string",
          "fit": "string",
          "care_instructions": "string",
          "location": "string",
          "description": "string"
        }
        """

        image_parts = []
        for image_path in image_paths:
            try:
                with open(image_path, 'rb') as f:
                    image_parts.append({
                        'inline_data': {
                            'mime_type': 'image/jpeg',
                            'data': f.read(),
                        }
                    })
            except FileNotFoundError:
                continue

        contents = [
            {
                'role': 'user',
                'parts': [
                    {'text': prompt},
                    *image_parts,
                ],
            }
        ]

        response = self._generate_content(contents)
        text = self._clean_text(response.text)
        try:
            return json.loads(text)
        except Exception:
            return {'raw': text}

    def generate_packing_list(self, payload):
        prompt = f"""
        Generate a travel packing list.

        Destination: {payload.get('destination')}
        Start Date: {payload.get('start_date')}
        End Date: {payload.get('end_date')}
        Categories: {payload.get('categories')}

        Return JSON format:
        [
            {{"name": "T-Shirt", "category": "clothing", "quantity": 3}}
        ]
        """

        response = self._generate_content([
            {
                'role': 'user',
                'parts': [
                    {'text': prompt},
                ]
            }
        ])

        text = self._clean_text(response.text)
        try:
            return json.loads(text)
        except Exception:
            return [
                {'name': 'T-Shirt', 'category': 'clothing', 'quantity': 3}
            ]

    def detect_barcode(self, image_path):
        prompt = "Look at this image and identify if there is a barcode or QR code. If found, return only the encoded text. If not found, return 'null'."

        with open(image_path, 'rb') as f:
            image_bytes = f.read()

        response = self._generate_content([
            {
                'role': 'user',
                'parts': [
                    {'text': prompt},
                    {
                        'inline_data': {
                            'mime_type': 'image/jpeg',
                            'data': image_bytes
                        }
                    }
                ]
            }
        ])

        res = response.text.strip().lower()
        if res == 'null' or 'not found' in res:
            return None
        return response.text.strip()

    def generate_description(self, metadata):
        prompt = f"Write a short, catchy description for a clothing item with these attributes: {metadata}. Limit to 2 sentences."
        response = self._generate_content([
            {
                'role': 'user',
                'parts': [
                    {'text': prompt}
                ]
            }
        ])
        return response.text