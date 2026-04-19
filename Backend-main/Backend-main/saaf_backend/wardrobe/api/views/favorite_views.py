# wardrobe/api/views/favorite_views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.favorite_service import FavoriteService
from wardrobe.services.enhanced.favorite_enhanced import SuperFavoriteService
class GetFavoritesView(APIView):

    def get(self, request):
        user_id = request.GET.get("user_id")
        type = request.GET.get("type")
        if not user_id:
            return Response({
                    "success": False,
                    "error": "user_id is required"
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        favorites = SuperFavoriteService.get_favorites(user_id, type)
        return Response({
                "success": True,
                "data": favorites
            }, 
            status=status.HTTP_200_OK
        )


class AddFavoriteView(APIView):

    def post(self, request):
        user_id = request.data.get("user_id")
        item_id = request.data.get("itemId")
        type = request.data.get("type")
        if not user_id or not item_id or not type:
            return Response({
                    "success": False,
                    "error": "user_id, itemId and type are required"
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            favorite_id = SuperFavoriteService.add_favorite(user_id, item_id, type)
            return Response({
                    "success": True,
                    "data": {"favorite_id": favorite_id}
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


class RemoveFavoriteView(APIView):

    def delete(self, request, favorite_id):
        SuperFavoriteService.remove_favorite(favorite_id)
        return Response({
                "success": True,
                "message": "Favorite removed successfully"
            }, 
            status=status.HTTP_200_OK
        )