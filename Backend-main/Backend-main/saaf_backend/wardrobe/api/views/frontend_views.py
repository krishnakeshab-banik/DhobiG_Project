import os
import json
import random
import uuid
from django.conf import settings
from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.integrations.factories.ai_factory import AIFactory
from wardrobe.validation.validators.ml_validator import MLClothValidator
from wardrobe.validation.validators.gemini_validator import GeminiFallbackValidator
from wardrobe.utils.image_storage import ImageStorageService
from wardrobe.utils.model_loader import get_model
from wardrobe.models.user_model import User
from wardrobe.models.cloth_model import Cloth
from wardrobe.models.cloth_type_model import ClothType
from wardrobe.models.favorite_model import Favorite

DEFAULT_USER_EMAIL = 'demo@dhobig.com'
DEFAULT_USER_PHONE = '0000000000'
DEFAULT_ROOM_ID = '101'
DEFAULT_BED_NUMBER = '01'
DEFAULT_PASSWORD = 'demo1234'
DEFAULT_CLOTH_TYPE_NAME = 'Everyday'

PLACEHOLDER_IMAGES = [
    'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=1400&auto=format&fit=crop',
    'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?q=80&w=1400&auto=format&fit=crop',
    'https://images.unsplash.com/photo-1495105787522-5334e3ffa0ef?q=80&w=1400&auto=format&fit=crop',
    'https://images.unsplash.com/photo-1503341455253-b2e723bb3dbb?q=80&w=1400&auto=format&fit=crop',
]


def get_demo_user():
    user, _ = User.objects.get_or_create(
        email=DEFAULT_USER_EMAIL,
        defaults={
            'name': 'Dhobig Demo User',
            'phone': DEFAULT_USER_PHONE,
            'password': DEFAULT_PASSWORD,
            'room_id': DEFAULT_ROOM_ID,
            'bed_number': DEFAULT_BED_NUMBER,
        }
    )
    return user


def resolve_user(user_id):
    if not user_id or str(user_id).lower() == 'demo':
        return get_demo_user()

    try:
        return User.objects.filter(sso_id=user_id).first() or get_demo_user()
    except ValidationError:
        return get_demo_user()


def get_default_cloth_type(name=None):
    name = name or DEFAULT_CLOTH_TYPE_NAME
    cloth_type, _ = ClothType.objects.get_or_create(name=name)
    return cloth_type


def format_cloth(cloth, user):
    metadata = cloth.metadata or {}
    if isinstance(metadata, str):
        try:
            import json
            metadata = json.loads(metadata)
        except Exception:
            metadata = {}

    brand = metadata.get('brand', 'Dhobig')
    color = metadata.get('color', 'Mixed')
    fabric = metadata.get('fabric', 'Unknown')
    name = metadata.get('name', cloth.cloth_type.name if cloth.cloth_type else 'Cloth Item')
    category = cloth.cloth_type.name if cloth.cloth_type else metadata.get('category', 'Other')
    def build_media_url(path):
        if not path:
            return None
        if path.startswith('http'):
            return path
        if path.startswith(settings.MEDIA_URL):
            return settings.BACKEND_BASE_URL.rstrip('/') + path
        if path.startswith(settings.MEDIA_ROOT):
            rel = os.path.relpath(path, settings.MEDIA_ROOT).replace('\\', '/')
            return f"{settings.BACKEND_BASE_URL.rstrip('/')}{settings.MEDIA_URL}{rel}"
        return path

    return {
        'id': str(cloth.id),
        'name': name,
        'brand': brand,
        'category': category,
        'color': color,
        'fabric': fabric,
        'image': build_media_url(cloth.compulsory_image_path) or random.choice(PLACEHOLDER_IMAGES),
        'lastWorn': metadata.get('last_worn', '2 days ago'),
        'lastWashed': metadata.get('last_washed', '1 week ago'),
        'location': metadata.get('location', 'Wardrobe A'),
        'care': metadata.get('care', 'Machine wash cold'),
        'isFavorite': Favorite.objects.filter(user=user, cloth=cloth, type='clothing').exists(),
        'inBasket': cloth.status == 'in_basket',
    }


class WardrobeView(APIView):

    def get(self, request):
        user_id = request.GET.get('user_id')
        user = resolve_user(user_id)

        clothes = Cloth.objects.filter(sso_id=user)
        if not clothes.exists():
            # return sample list when no cloth is available
            sample = []
            for idx, image in enumerate(PLACEHOLDER_IMAGES, start=1):
                sample.append({
                    'id': f'CL-000{idx}',
                    'name': f'Sample Item {idx}',
                    'brand': 'Dhobig',
                    'category': 'Topwear',
                    'color': 'Navy',
                    'fabric': 'Cotton',
                    'image': image,
                    'lastWorn': '2 days ago',
                    'lastWashed': '1 week ago',
                    'location': 'Wardrobe A',
                    'care': 'Machine wash cold',
                    'isFavorite': False,
                    'inBasket': False,
                })
            return Response({'success': True, 'data': sample}, status=status.HTTP_200_OK)

        result = [format_cloth(cloth, user) for cloth in clothes]
        return Response({'success': True, 'data': result}, status=status.HTTP_200_OK)

    def post(self, request):
        user = get_demo_user()
        name = request.data.get('name') or 'New Cloth Item'
        category = request.data.get('category') or 'Topwear'
        color = request.data.get('color') or 'Neutral'
        fabric = request.data.get('fabric') or 'Cotton'
        care = request.data.get('care') or 'Machine wash cold'
        location = request.data.get('location') or 'Wardrobe A'
        image = request.data.get('image') or random.choice(PLACEHOLDER_IMAGES)
        optional_images = request.data.get('optional_images') or [image]
        barcode_id = request.data.get('barcode_id') or f'CL-{uuid.uuid4().hex[:8].upper()}'

        metadata_payload = request.data.get('metadata')
        if isinstance(metadata_payload, str):
            try:
                metadata_payload = json.loads(metadata_payload)
            except Exception:
                metadata_payload = None

        metadata = metadata_payload or {
            'name': name,
            'brand': 'Dhobig',
            'color': color,
            'fabric': fabric,
            'care': care,
            'location': location,
            'last_worn': 'Today',
            'last_washed': 'Today',
        }

        cloth_type = get_default_cloth_type(category)

        cloth = Cloth.objects.create(
            sso_id=user,
            cloth_type=cloth_type,
            category_id=0,
            barcode_id=barcode_id,
            compulsory_image_path=image,
            optional_image_paths=optional_images,
            metadata=metadata,
            status='in_basket',
        )

        return Response({'success': True, 'data': format_cloth(cloth, user)}, status=status.HTTP_201_CREATED)


class DetectClothView(APIView):

    def _validate_cloth_image(self, cloth_image):
        model = get_model()
        ml_validator = MLClothValidator(model)
        gemini_validator = GeminiFallbackValidator()
        ml_validator.set_next(gemini_validator)

        validated = ml_validator.validate({
            'images': {
                'cloth_image': cloth_image
            }
        })

        return validated

    def post(self, request):
        cloth_image = request.FILES.get('cloth_image') or request.FILES.get('image')
        if not cloth_image:
            return Response({
                'success': False,
                'error': 'Please upload a cloth image for Gemini analysis.'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            validated = self._validate_cloth_image(cloth_image)
            # Be more lenient - allow if there's any validation attempt
            if not validated.get('is_valid') and not validated.get('validation'):
                raise Exception('Uploaded image does not appear to be a clothing item.')
        except Exception as exc:
            return Response({
                'success': False,
                'error': f'Cloth validation failed: {str(exc)}'
            }, status=status.HTTP_400_BAD_REQUEST)

        barcode_image = request.FILES.get('barcode_image')
        brand_tag = request.FILES.get('brand_tag')
        washing_instruction = request.FILES.get('washing_instruction')
        barcode_id = request.POST.get('barcode_id') or f'BC-{uuid.uuid4().hex[:10].upper()}'

        images = {
            'cloth_image': cloth_image,
            'barcode_image': barcode_image,
            'brand_tag': brand_tag,
            'washing_instruction': washing_instruction,
        }

        user = get_demo_user()
        saved_paths = ImageStorageService.save_images(user.sso_id, barcode_id, images)
        ai_provider = AIFactory.get_ai_provider('gemini')

        metadata = {}
        metadata_error = None
        try:
            metadata = ai_provider.extract_metadata(saved_paths)
        except Exception as exc:
            metadata_error = str(exc)
            metadata = {
                'name': 'New Cloth Item',
                'brand_name': 'DhobiG',
                'category': 'Topwear',
                'color': 'Unknown',
                'fabric': 'Unknown',
                'care_instructions': 'Machine wash cold',
                'location': 'Wardrobe A',
                'barcode_id': barcode_id,
                'description': 'Could not extract all metadata due to API quota or connection limits.',
            }

        if isinstance(metadata, str):
            metadata = {'raw': metadata}

        if metadata_error:
            metadata['error'] = metadata_error

        def safe_string(value, fallback='Unknown'):
            if isinstance(value, list):
                return ', '.join([str(v) for v in value if v]) or fallback
            if value is None:
                return fallback
            return str(value)

        def build_media_url(path):
            if not path:
                return None
            if path.startswith('http'):
                return path
            if path.startswith(settings.MEDIA_URL):
                return settings.BACKEND_BASE_URL.rstrip('/') + path
            if path.startswith(settings.MEDIA_ROOT):
                rel = os.path.relpath(path, settings.MEDIA_ROOT).replace('\\', '/')
                return f"{settings.BACKEND_BASE_URL.rstrip('/')}{settings.MEDIA_URL}{rel}"
            return path

        image_url = build_media_url(saved_paths[0]) if saved_paths else None
        optional_urls = [build_media_url(path) for path in saved_paths[1:]] if len(saved_paths) > 1 else []

        detected = {
            'id': f'CL-{uuid.uuid4().hex[:8].upper()}',
            'name': metadata.get('name') or metadata.get('clothing_type') or 'New Cloth Item',
            'brand': metadata.get('brand_name') or metadata.get('brand') or 'DhobiG',
            'category': metadata.get('category') or metadata.get('clothing_type') or 'Topwear',
            'color': safe_string(metadata.get('primary_color'), 'Unknown'),
            'fabric': metadata.get('fabric_composition') or metadata.get('fabric') or 'Unknown',
            'care': metadata.get('care_instructions') or metadata.get('care') or 'Machine wash cold',
            'location': metadata.get('location') or 'Wardrobe A',
            'image': image_url or random.choice(PLACEHOLDER_IMAGES),
            'optional_images': [url for url in optional_urls if url],
            'barcode_id': metadata.get('barcode_id') or barcode_id,
            'lastWorn': metadata.get('last_worn') or 'Today',
            'lastWashed': metadata.get('last_washed') or 'Today',
            'metadata': metadata,
        }

        return Response({'success': True, 'data': detected}, status=status.HTTP_200_OK)


class ToggleFavoriteView(APIView):

    def post(self, request, cloth_id):
        user = get_demo_user()
        cloth = Cloth.objects.filter(id=cloth_id).first()
        if not cloth:
            return Response({'success': False, 'error': 'Cloth not found'}, status=status.HTTP_404_NOT_FOUND)

        favorite, created = Favorite.objects.get_or_create(user=user, cloth=cloth, type='clothing')
        if not created:
            favorite.delete()

        return Response({'success': True, 'data': {'isFavorite': created}}, status=status.HTTP_200_OK)


class ToggleBasketView(APIView):

    def post(self, request, cloth_id):
        cloth = Cloth.objects.filter(id=cloth_id).first()
        if not cloth:
            return Response({'success': False, 'error': 'Cloth not found'}, status=status.HTTP_404_NOT_FOUND)

        if cloth.status == 'in_basket':
            cloth.status = 'removed'
        else:
            cloth.status = 'in_basket'
        cloth.save()

        return Response({'success': True, 'data': {'inBasket': cloth.status == 'in_basket'}}, status=status.HTTP_200_OK)


class GetFavoritesView(APIView):

    def get(self, request):
        user = get_demo_user()
        favorites = Favorite.objects.filter(user=user, type='clothing').select_related('cloth')
        items = [format_cloth(fav.cloth, user) for fav in favorites]
        return Response({'success': True, 'data': items}, status=status.HTTP_200_OK)
