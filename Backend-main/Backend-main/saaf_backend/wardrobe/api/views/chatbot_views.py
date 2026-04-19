import json
import requests
from django.conf import settings
from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.api.views.frontend_views import get_demo_user
from wardrobe.models.cloth_model import Cloth
from wardrobe.models.itinerary_model import ItineraryDay
from wardrobe.models.trip_model import Trip

OLLAMA_SESSION = requests.Session()
OLLAMA_FALLBACK_MODELS = ["llama3-mini", "llama3"]


class ChatbotView(APIView):
    def get(self, request):
        return Response({
            "success": True,
            "message": "DhobiAI is ready to help!"
        })

    def _safe_text(self, value, fallback='Unknown'):
        if isinstance(value, list):
            return ', '.join([str(v) for v in value if v]) or fallback
        if value is None:
            return fallback
        return str(value)

    def _extract_cloth_summary(self, cloth):
        metadata = cloth.metadata or {}
        if isinstance(metadata, str):
            try:
                metadata = json.loads(metadata)
            except Exception:
                metadata = {}

        return {
            'name': self._safe_text(metadata.get('name') or cloth.cloth_type.name if cloth.cloth_type else None, 'Unnamed Item'),
            'brand': self._safe_text(metadata.get('brand') or metadata.get('brand_name') or 'DhobiAI'),
            'category': self._safe_text(metadata.get('category') or metadata.get('clothing_type') or (cloth.cloth_type.name if cloth.cloth_type else None), 'Other'),
            'color': self._safe_text(metadata.get('primary_color') or metadata.get('color') or 'Mixed'),
            'fabric': self._safe_text(metadata.get('fabric_composition') or metadata.get('fabric') or 'Unknown'),
            'care': self._safe_text(metadata.get('care_instructions') or metadata.get('care') or 'Machine wash cold'),
            'location': self._safe_text(metadata.get('location') or 'Wardrobe A'),
            'status': self._safe_text(cloth.status, 'available'),
        }

    def _build_wardrobe_context(self, user):
        clothes = Cloth.objects.filter(sso_id=user)
        if not clothes.exists():
            return 'The user has no saved wardrobe items yet. Encourage them to upload garment images to personalize recommendations.'

        items = []
        for cloth in clothes[:4]:  # Reduced from 12 to 4 items
            summary = self._extract_cloth_summary(cloth)
            items.append(
                f"{summary['name']} ({summary['category']}), {summary['color']} {summary['fabric']}"
            )

        return f"Saved wardrobe items ({clothes.count()} total): {'. '.join(items)}"

    def _build_itinerary_context(self, user, trip_id=None):
        trip = None
        if trip_id:
            trip = Trip.objects.filter(id=trip_id, user=user).first()

        if trip is None:
            trip = Trip.objects.filter(user=user).first()

        if not trip:
            return 'The user has not created a trip itinerary yet.'

        return f"Trip '{self._safe_text(trip.title)}' to {self._safe_text(trip.destination)} from {trip.start_date} to {trip.end_date}."

    def _resolve_user(self, user_id):
        if not user_id or str(user_id).lower() == 'demo':
            return get_demo_user()

        try:
            return get_demo_user().__class__.objects.filter(sso_id=user_id).first() or get_demo_user()
        except ValidationError:
            return get_demo_user()

    def _parse_ollama_result(self, result):
        if isinstance(result, dict):
            choices = result.get('choices')
            if isinstance(choices, list) and len(choices) > 0:
                choice = choices[0]
                if isinstance(choice, dict):
                    return (
                        choice.get('message', {}).get('content')
                        or choice.get('content')
                        or choice.get('text')
                    )
            return result.get('response') or result.get('output') or result.get('text')

        if isinstance(result, list) and len(result) > 0:
            first = result[0]
            if isinstance(first, dict):
                return (
                    first.get('message', {}).get('content')
                    or first.get('content')
                    or first.get('text')
                )
            return str(first)

        return None

    def _call_ollama(self, payload):
        base_url = settings.OLLAMA_API_URL.rstrip('/')
        chat_url = f"{base_url}/v1/chat/completions"
        timeout = getattr(settings, 'OLLAMA_REQUEST_TIMEOUT', 10)

        try:
            response = OLLAMA_SESSION.post(chat_url, json=payload, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ReadTimeout:
            raise
        except requests.RequestException:
            # Try a smaller or fallback local model if chat completion fails quickly.
            fallback_models = [payload.get('model')] + [m for m in OLLAMA_FALLBACK_MODELS if m != payload.get('model')]
            for model in fallback_models:
                try:
                    fallback_payload = {**payload, 'model': model}
                    response = OLLAMA_SESSION.post(chat_url, json=fallback_payload, timeout=timeout)
                    response.raise_for_status()
                    return response.json()
                except requests.exceptions.ReadTimeout:
                    raise
                except requests.RequestException:
                    continue

            fallback_url = f"{base_url}/v1/completions"
            prompt = '\n'.join([message.get('content', '') for message in payload.get('messages', [])])
            fallback_payload = {
                'model': payload['model'],
                'prompt': prompt,
                'temperature': payload.get('temperature', 0.65),
                'max_tokens': payload.get('max_tokens', 256),
            }
            response = OLLAMA_SESSION.post(fallback_url, json=fallback_payload, timeout=timeout)
            response.raise_for_status()
            return response.json()

    def post(self, request):
        message = request.data.get("message", "")
        if not message:
            return Response({"success": False, "error": "No message provided"}, status=status.HTTP_400_BAD_REQUEST)

        user_id = request.data.get('user_id')
        trip_id = request.data.get('trip_id')
        user = self._resolve_user(user_id)

        wardrobe_context = self._build_wardrobe_context(user)
        itinerary_context = self._build_itinerary_context(user, trip_id=trip_id)

        user_prompt = (
            f"Use the user's wardrobe and itinerary data to answer questions with practical outfit recommendations. "
            f"Wardrobe context: {wardrobe_context}. "
            f"Travel context: {itinerary_context}. "
            f"User query: {message}"
        )

        payload = {
            "model": settings.OLLAMA_MODEL_NAME,
            "messages": [
                {"role": "system", "content": "You are DhobiAI, a fashion assistant that recommends outfits and packing advice based on wardrobe, weather, occasion, and itinerary."},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.65,
            "max_tokens": 256,
        }

        try:
            result = self._call_ollama(payload)
            reply = self._parse_ollama_result(result) or 'Sorry, I could not generate a recommendation right now.'

            return Response({
                "success": True,
                "data": {
                    "reply": reply
                }
            }, status=status.HTTP_200_OK)
        except requests.exceptions.HTTPError as e:
            body = e.response.text if e.response is not None else str(e)
            return Response({
                "success": True,
                "data": {
                    "reply": f"Sorry, the Ollama conversation failed. (HTTP {e.response.status_code if e.response is not None else 'error'}: {body})"
                }
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                "success": True,
                "data": {
                    "reply": f"Sorry, I'm having trouble connecting to Ollama right now. (Error: {str(e)})"
                }
            }, status=status.HTTP_200_OK)
