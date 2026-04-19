# wardrobe/api/views/collection_views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.enhanced.collection_enhanced import SuperCollectionService
from wardrobe.services.collection_service import CollectionService

# wardrobe/api/views/collection_views.py

class GetCollectionsView(APIView):

    def get(self, request):

        user_id = request.GET.get("user_id")
        if not user_id:
            return Response({
                    "success": False,
                    "error": "user_id is required"
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        collections = SuperCollectionService.get_collections(user_id)
        return Response({
                "success": True,
                "data": collections
            }, status=status.HTTP_200_OK
        )
    
class CreateCollectionView(APIView):

    def post(self, request):

        user_id = request.data.get("user_id")
        name = request.data.get("name")
        items = request.data.get("items")

        if not user_id or not name or items is None:
            return Response({
                "success": False,
                "error": "user_id, name and items are required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            collection_id = SuperCollectionService.create_collection(user_id, name, items)

            return Response({
                "success": True,
                "data": {"collection_id": collection_id}
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)