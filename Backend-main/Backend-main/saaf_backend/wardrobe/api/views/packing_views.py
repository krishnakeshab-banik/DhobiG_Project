from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.packing_service import PackingService
from wardrobe.services.enhanced.packing_enhanced import SuperPackingService
service = SuperPackingService()

class GeneratePackingView(APIView):

    def post(self, request):
        trip_id = request.data.get("trip_id")
        categories = request.data.get("categories", [])

        if not trip_id:
            return Response({
                "success": False,
                "error": "trip_id required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            items = service.generate_packing(trip_id, categories)

            return Response({
                "success": True,
                "data": [i.id for i in items]
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        

class GetPackingView(APIView):

    def get(self, request, trip_id):
        items = service.get_packing(trip_id)

        data = []
        for i in items:
            data.append({
                "id": i.id,
                "name": i.name,
                "quantity": i.quantity,
                "packed": i.is_packed
            })

        return Response({
            "success": True,
            "data": data
        }, status=status.HTTP_200_OK)
    
class AddPackingItemView(APIView):
    def post(self, request):
        trip_id = request.data.get("trip_id")
        name = request.data.get("name")

        if not trip_id or not name:
            return Response({
                "success": False,
                "error": "trip_id and name required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            item = service.add_item(trip_id, request.data)

            return Response({
                "success": True,
                "data": {"id": item.id}
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })

class GetPackingItemView(APIView):
    def get(self, request, item_id):
        try:
            item = service.get_item(item_id)

            return Response({
                "success": True,
                "data": {
                    "id": item.id,
                    "name": item.name,
                    "quantity": item.quantity,
                    "packed": item.is_packed
                }
            })
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
             
class UpdatePackingItemView(APIView):

    def patch(self, request, item_id):
        try:
            item = service.update_item(item_id, request.data)

            return Response({
                "success": True,
                "data": {
                    "id": item.id,
                    "quantity": item.quantity,
                    "packed": item.is_packed
                }
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        

class DeletePackingItemView(APIView):
    def delete(self, request, item_id):
        try:
            result = service.delete_item(item_id)
            return Response({
                "success": True,
                "data": result
            })
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        


class ClearPackingView(APIView):
    def delete(self, request, trip_id):
        try:
            result = service.clear_packing(trip_id)

            return Response({
                "success": True,
                "data": result
            })
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
class PackingSummaryView(APIView):
    def get(self, request, trip_id):
        try:
            data = service.get_summary(trip_id)

            return Response({
                "success": True,
                "data": data
            })
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })


        

        