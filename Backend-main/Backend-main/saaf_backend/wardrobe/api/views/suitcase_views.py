from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.suitcase_service import SuitcaseService
from wardrobe.services.enhanced.suitcase_enhanced import SuperSuitcaseService

service = SuperSuitcaseService()

class GetSuitcaseView(APIView):

    def get(self, request, trip_id):
        layout = service.get_layout(trip_id)

        data = []
        for i in layout:
            data.append({
                "id": i.id,
                "x": i.x,
                "y": i.y,
                "slot": i.slot
            })

        return Response({
            "success": True,
            "data": data
        })

class AddSuitcaseItemView(APIView):

    def post(self, request):
        trip_id = request.data.get("trip_id")
        packing_item_id = request.data.get("packing_item_id")

        try:
            item = service.add_item(trip_id, packing_item_id)

            return Response({
                "success": True,
                "data": {"id": item.id}
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        

class UpdateSuitcaseItemView(APIView):

    def patch(self, request, item_id):
        try:
            item = service.place_item(item_id, request.data)

            return Response({
                "success": True,
                "data": {
                    "id": item.id,
                    "x": item.x,
                    "y": item.y,
                    "slot": item.slot
                }
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        

class RemoveSuitcaseItemView(APIView):

    def delete(self, request, item_id):
        service.remove_item(item_id)

        return Response({
            "success": True,
            "message": "Removed"
        })
    

class ClearSuitcaseView(APIView):
    def delete(self, request, trip_id):
        try:
            result = service.clear_suitcase(trip_id)

            return Response({
                "success": True,
                "data": result
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
class GetSuitcaseItemView(APIView):
    def get(self, request, item_id):
        try:
            item = service.get_item(item_id)

            return Response({
                "success": True,
                "data": {
                    "id": item.id,
                    "x": item.x,
                    "y": item.y,
                    "slot": item.slot
                }
            })
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
class BulkUpdateSuitcaseView(APIView):
    def patch(self, request):
        try:
            items = service.bulk_update(request.data)

            return Response({
                "success": True,
                "data": [
                    {
                        "id": i.id,
                        "x": i.x,
                        "y": i.y,
                        "slot": i.slot
                    } for i in items
                ]
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
