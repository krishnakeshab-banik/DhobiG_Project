from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.outfit_service import OutfitService
from wardrobe.services.enhanced.outfit_enhanced import SuperOutfitService
service = SuperOutfitService()

class AssignOutfitView(APIView):

    def post(self, request, day_id):
        cloth_ids = request.data.get("cloth_ids")

        if not cloth_ids:
            return Response({
                    "success": False,
                    "error": "cloth_ids required"
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            outfit = service.assign_outfit(day_id, cloth_ids)
            return Response({
                    "success": True,
                    "data": {"outfit_id": outfit.id}
                }, 
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response({
                    "success": False,
                    "error": str(e)
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
class GetOutfitView(APIView):

    def get(self, request, day_id):
        try:
            data = service.get_outfit(day_id)

            return Response({
                "success": True,
                "data": data
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteOutfitView(APIView):

    def delete(self, request, outfit_id):
        try:
            service.delete_outfit(outfit_id)

            return Response({
                "success": True,
                "message": "Outfit deleted"
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        

class UpdateOutfitView(APIView):
    def put(self, request, outfit_id):
        cloth_ids = request.data.get("cloth_ids")

        if not cloth_ids:
            return Response({
                "success": False,
                "error": "cloth_ids required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            service.update_outfit(outfit_id, cloth_ids)

            return Response({
                "success": True,
                "message": "Outfit updated"
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
class RemoveOutfitItemView(APIView):
    def delete(self, request, outfit_item_id):
        try:
            service.remove_item(outfit_item_id)

            return Response({
                "success": True,
                "message": "Item removed"
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        

class AddOutfitItemView(APIView):
    def post(self, request, outfit_id):
        cloth_id = request.data.get("cloth_id")

        if not cloth_id:
            return Response({
                "success": False,
                "error": "cloth_id required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            item = service.add_item(outfit_id, cloth_id)

            return Response({
                "success": True,
                "data": {"item_id": item.id}
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        

        
