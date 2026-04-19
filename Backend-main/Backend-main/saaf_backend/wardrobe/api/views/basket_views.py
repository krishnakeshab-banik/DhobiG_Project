import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.basket_service import BasketService
    
## ----------------------- Code Below Added in Third Iteration ----------------------------------

## Add Cloth to  Basket API
class AddClothToBasketView(APIView):
    def post(self, request):
        body = json.loads(request.body)
        basket_id = body.get("basket_id")
        cloth_id = body.get("cloth_id")
        result = BasketService.add_cloth_to_basket(
            basket_id,
            cloth_id,
            request.user.id
        )

        return Response({
                "success": True,
                "data": result
            },
            status=status.HTTP_200_OK
        )
    
## Get Room Baskets API
class RoomBasketView(APIView):
    def get(self, request):
        room_id = request.GET.get("room_id")
        baskets = BasketService.get_room_baskets(room_id)
        return Response({
                "success": True,
                "data": baskets
            },
            status=status.HTTP_200_OK
        )
    
## ----------------- Code Below Added in Fourth Iteration -----------------------
class CreateBasketView(APIView):

    def post(self, request):

        room_id = request.data.get("room_id")
        owner_user_id = request.data.get("owner_user_id")

        basket = BasketService.create_basket(
            room_id,
            owner_user_id
        )

        return Response({
            "success": True,
            "data": basket
        }, status=status.HTTP_201_CREATED)