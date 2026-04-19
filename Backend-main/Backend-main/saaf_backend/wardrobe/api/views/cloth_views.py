import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from wardrobe.services.cloth_service import ClothService
from wardrobe.validation.facade.cloth_validation_facade import ClothValidationFacade
from wardrobe.utils.model_loader import get_model
from wardrobe.services.enhanced.cloth_enhanced import SuperClothService
class ClothRegistrationView(APIView):

    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):

        user_id = request.data.get("user_id")
        cloth_type_id = request.data.get("cloth_type_id")

        barcode_id = request.data.get("barcode_id")
        barcode_image = request.FILES.get("barcode_image")

        if not user_id or not cloth_type_id:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "VALIDATION_ERROR",
                        "message": "user_id and cloth_type_id are required"
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        cloth_image = request.FILES.get("cloth_image")

        if not cloth_image:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "VALIDATION_ERROR",
                        "message": "cloth_image is required"
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        images = {
            "cloth_image": cloth_image,
            "brand_tag": request.FILES.get("brand_tag"),
            "washing_instruction": request.FILES.get("washing_instruction")
        }

        try:

            model = get_model()
            facade = ClothValidationFacade(model)

            validated = facade.validate_request(
                barcode_input=barcode_id,
                barcode_image=barcode_image,
                images=images
            )

            if not validated.get('is_valid'):
                raise Exception('Cloth validation failed')

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "VALIDATION_FAILED",
                        "message": str(e)
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            service = SuperClothService()

            cloth = service.register_cloth(
                user_id=user_id,
                barcode_id=validated["barcode_id"],
                images=images,
                cloth_type_id=cloth_type_id   # ✅ FIX
            )

            return Response(
                {
                    "success": True,
                    "data": {
                        "id": cloth.id,
                        "barcode_id": cloth.barcode_id,
                        "status": cloth.status
                    }
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": e.__class__.__name__,
                        "message": str(e)
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

class UserClothesView(APIView):

    def get(self, request, user_id):

        service = SuperClothService()
        clothes = service.get_user_clothes(user_id)

        return Response(
            {
                "success": True,
                "data": clothes
            },
            status=status.HTTP_200_OK
        )
    

class ClothDetailView(APIView):

    def get(self, request, cloth_id):

        try:
            service = SuperClothService()
            cloth = service.get_cloth_detail(cloth_id)

            return Response(
                {
                    "success": True,
                    "data": {
                        "id": cloth.id,
                        "barcode_id": cloth.barcode_id,
                        "status": cloth.status,
                        "metadata": cloth.metadata,
                        "image": cloth.compulsory_image_path,
                        "optional_images": cloth.optional_image_paths
                    }
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": e.__class__.__name__,
                        "message": str(e)
                    }
                },
                status=status.HTTP_404_NOT_FOUND
            )

class DeleteClothView(APIView):

    def delete(self, request, cloth_id):

        try:
            service = SuperClothService()
            result = service.delete_cloth(cloth_id)

            return Response(
                {
                    "success": True,
                    "data": result
                },
                status=status.HTTP_200_OK   # ✅ FIXED
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": e.__class__.__name__,
                        "message": str(e)
                    }
                },
                status=status.HTTP_404_NOT_FOUND
            )
    
## Manage Clothes API
class ManageClothesView(APIView):
    def get(self, request, user_id):
        clothes = SuperClothService.get_user_clothes(user_id)
        return Response({
                "success": True,
                "data": clothes
            },
            status=status.HTTP_201_CREATED
        )
    
## Edit Cloth API
class UpdateClothView(APIView):

    def patch(self, request, cloth_id):

        try:
            service = SuperClothService()

            cloth = service.update_cloth(
                cloth_id,
                request.data
            )

            return Response(
                {
                    "success": True,
                    "data": {
                        "id": cloth.id,
                        "metadata": cloth.metadata
                    }
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": e.__class__.__name__,
                        "message": str(e)
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )
