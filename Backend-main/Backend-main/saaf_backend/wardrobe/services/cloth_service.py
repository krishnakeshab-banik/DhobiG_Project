import json
from datetime import datetime
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import (
    BarcodeAlreadyExistsException,
    ResourceNotFoundException
)
from wardrobe.models.user_model import User
from wardrobe.utils.image_storage import ImageStorageService
from wardrobe.integrations.factories.ai_factory import AIFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class ClothService:

    repo = RepositoryFactory.get_cloth_repository()

    def __init__(self):
        self.cloth_repo = RepositoryFactory.get_cloth_repository()
        self.ai_provider = AIFactory.get_ai_provider("gemini")
        self.event_manager = event_manager

    @staticmethod
    def validate_barcode(barcode_id):
        # 🔐 SECURITY START
        validate_required_fields({"barcode_id": barcode_id}, ["barcode_id"])
        validate_string_length(barcode_id, "barcode_id")
        # 🔐 SECURITY END

        cloth = ClothService.repo.find_by_barcode(barcode_id)
        return cloth is not None


    def register_cloth(self, user_id, barcode_id, images, cloth_type_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields(
            {
                "user_id": user_id,
                "barcode_id": barcode_id,
                "images": images,
                "cloth_type_id": cloth_type_id
            },
            ["user_id", "barcode_id", "images", "cloth_type_id"]
        )
        validate_string_length(barcode_id, "barcode_id")

        # image validation (non-invasive)
        if not isinstance(images, dict) or len(images) == 0:
            raise ValidationException("Images must be a non-empty dictionary")

        non_empty_images = [img for img in images.values() if img is not None]

        if len(non_empty_images) == 0:
            raise ValidationException("At least one image is required")

        if len(non_empty_images) > 10:
            raise ValidationException("Too many images uploaded")

        # 🔐 SECURITY END

        if ClothService.repo.find_by_barcode(barcode_id):
            raise BarcodeAlreadyExistsException

        saved_image_paths = ImageStorageService.save_images(
            user_id,
            barcode_id,
            images
        )

        # metadata = self.ai_provider.extract_metadata(saved_image_paths)
        
        try:
            metadata = self.ai_provider.extract_metadata(saved_image_paths)

        except Exception as e:
            print("⚠️ Gemini failed:", str(e))

            metadata = {
                "source": "fallback",
                "message": "Metadata extraction temporarily unavailable"
            }

        event = {
            "event": "CLOTH_REGISTERED",
            "metadata": metadata
        }

        self.event_manager.notify(event)

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        user = User.objects.get(sso_id=user_id)

        cloth_data = {
            "sso_id": user,
            "barcode_id": barcode_id,
            "cloth_type_id": cloth_type_id,
            "metadata": metadata,
            "compulsory_image_path": saved_image_paths[0] if saved_image_paths else None,
            "optional_image_paths": saved_image_paths,
            "status": "in_basket"
        }

        cloth = self.cloth_repo.create_cloth(cloth_data)

        event = {
            "event_type": "cloth_registered",
            "sso_id": str(user_id),
            "data": {
                "cloth_id": cloth.id,
                "barcode_id": barcode_id
            }
        }

        self.event_manager.notify(event)

        return cloth


    @staticmethod
    def get_cloth_detail(cloth_id):

        # 🔐 SECURITY START
        validate_required_fields({"cloth_id": cloth_id}, ["cloth_id"])
        # 🔐 SECURITY END

        cloth = ClothService.repo.find_by_id(cloth_id)

        if not cloth:
            raise ResourceNotFoundException("Cloth")

        return cloth


    @staticmethod
    def get_user_clothes(user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        clothes = ClothService.repo.find_by_sso_id(user_id)
        result = []
        for cloth in clothes:
            image = cloth.compulsory_image_path

            metadata = cloth.metadata
            if isinstance(metadata, str):
                try:
                    metadata = json.loads(metadata)
                except:
                    metadata = {}

            result.append({
                "id": cloth.id,
                "image": image,
                "gender_category": metadata.get("gender_category"),
                "pattern": metadata.get("pattern"),
                "location": cloth.status
            })

        return result


    @staticmethod
    def delete_cloth(cloth_id):

        # 🔐 SECURITY START
        validate_required_fields({"cloth_id": cloth_id}, ["cloth_id"])
        # 🔐 SECURITY END

        cloth = ClothService.repo.find_by_id(cloth_id)

        if not cloth:
            raise ResourceNotFoundException("Cloth")

        # 🔐 SECURITY START (ownership check best possible)
        if hasattr(cloth, "sso_id"):
            validate_authenticated(cloth.sso_id)
        # 🔐 SECURITY END

        ClothService.repo.delete_cloth(cloth_id)

        return {
            "message": "Cloth deleted successfully"
        }


    @staticmethod
    def update_cloth(cloth_id, update_data):

        # 🔐 SECURITY START
        validate_required_fields({"cloth_id": cloth_id}, ["cloth_id"])
        if not isinstance(update_data, dict):
            raise ValidationException("Invalid update data")
        # 🔐 SECURITY END

        import json

        cloth = ClothService.repo.find_by_id(cloth_id)
        if not cloth:
            raise ResourceNotFoundException("Cloth")

        # 🔐 SECURITY START (ownership)
        if hasattr(cloth, "sso_id"):
            validate_authenticated(cloth.sso_id)
        # 🔐 SECURITY END

        metadata = cloth.metadata

        if isinstance(metadata, str):
            try:
                metadata = json.loads(metadata)
            except:
                metadata = {}

        if metadata is None:
            metadata = {}

        allowed_fields = ["clothing_type", "gender_category", "sleeve_type", "pattern"]

        for key in allowed_fields:
            if key in update_data:
                metadata[key] = update_data[key]

        cloth.metadata = metadata
        cloth.save()

        from wardrobe.observers.event_instance import event_manager

        event_manager.notify({
            "event_type": "CLOTH_UPDATED",
            "sso_id": str(cloth.sso_id),
            "data": {
                "cloth_id": str(cloth.id),
                "updated_fields": list(update_data.keys())
            }
        })

        return cloth