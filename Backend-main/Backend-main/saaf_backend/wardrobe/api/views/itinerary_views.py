from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.itinerary_service import ItineraryService
from wardrobe.services.enhanced.itinerary_enhanced import SuperItineraryService
service = SuperItineraryService()

class AddItineraryDayView(APIView):
    def post(self, request, trip_id):
        try:
            day = service.add_day(trip_id, request.data)
            return Response({
                    "success": True,
                    "data": {"day_id": day.id}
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
        
class GetItineraryView(APIView):
    def get(self, request, trip_id):
        try:
            days = service.get_trip_days(trip_id)
            data = []
            for d in days:
                data.append({
                    "id": d.id,
                    "date": d.date,
                    "title": d.title,
                    "activity": d.activity
                })

            return Response({
                    "success": True,
                    "data": data
                }, 
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response({
                    "success": False,
                    "error": str(e)
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
class UpdateItineraryView(APIView):
    def patch(self, request, day_id):
        try:
            day = service.update_day(day_id, request.data)
            return Response({
                    "success": True,
                    "data": {
                        "id": day.id,
                        "title": day.title
                    }
                }, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response({
                    "success": False,
                    "error": str(e)
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )

class DeleteItineraryView(APIView):

    def delete(self, request, day_id):
        try:
            service.delete_day(day_id)
            return Response({
                    "success": True,
                    "message": "Deleted"
                }, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response({
                    "success": False,
                    "error": str(e)
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
class GetDayByDateView(APIView):
    def get(self, request, trip_id):
        date = request.query_params.get("date")

        if not date:
            return Response({
                "success": False,
                "error": "date required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            day = service.get_day_by_date(trip_id, date)

            return Response({
                "success": True,
                "data": {
                    "id": day.id,
                    "date": day.date,
                    "title": day.title,
                    "activity": day.activity
                }
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
class GetItineraryDayView(APIView):
    def get(self, request, day_id):
        try:
            d = service.get_day(day_id)

            return Response({
                "success": True,
                "data": {
                    "id": d.id,
                    "date": d.date,
                    "title": d.title,
                    "activity": d.activity
                }
            })

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            })
        
        