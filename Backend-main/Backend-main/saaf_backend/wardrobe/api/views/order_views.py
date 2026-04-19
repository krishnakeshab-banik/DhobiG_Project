from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from wardrobe.services.order_service import OrderService

## --------------------- Code Below Added in Third Iteration --------------------
class CreateOrderView(APIView):

    def post(self, request):

        user_id = request.data.get("user_id")
        cloth_ids = request.data.get("cloth_ids")
        pickup_date = request.data.get("pickup_date")

        if not user_id or not cloth_ids or not pickup_date:
            return Response({
                "success": False,
                "error": "user_id, cloth_ids and pickup_date are required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        order_id = OrderService.create_order(user_id, cloth_ids, pickup_date)

        return Response({
            "success": True,
            "data": { "order_id": order_id}
            },
            status=status.HTTP_201_CREATED
        )


class OrderHistoryView(APIView):

    def get(self, request):

        user_id = request.GET.get("user_id")
        orders = OrderService.get_user_orders(user_id)
        return Response({
            "success": True,
            "data": orders
            },
            status=status.HTTP_200_OK
        )