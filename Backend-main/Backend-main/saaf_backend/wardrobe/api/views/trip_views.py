from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.trip_service import TripService
from wardrobe.services.enhanced.trip_enhanced import SuperTripService

trip_service = SuperTripService()

class CreateTripView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")
        title = request.data.get("title")
        destination = request.data.get("destination")
        startDate = request.data.get("startDate")
        endDate = request.data.get("endDate")

        if not user_id:
            return Response({
                    "success": False,
                    "error": "user_id is required"
                }, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            data = {
                "user_id": user_id,
                "title": title,
                "destination": destination,
                "startDate": startDate,
                "endDate": endDate
            }

            trip = trip_service.create_trip(user_id, data)
            return Response({
                    "success": True,
                    "data": {"trip_id": trip.id}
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
        
class GetTripView(APIView):
    def get(self, request, trip_id):
        try:
            trip = trip_service.get_trip(trip_id)  # ✅ FIXED

            return Response({
                "success": True,
                "data": {
                    "id": trip.id,
                    "title": trip.title,
                    "destination": trip.destination,
                    "start_date": trip.start_date,
                    "end_date": trip.end_date
                }
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_404_NOT_FOUND)
        
class UpdateTripView(APIView):
    def put(self, request, trip_id):
        try:
            trip_service.update_trip(trip_id, request.data)  # ✅ FIXED

            return Response({
                "success": True,
                "message": "Trip Updated"
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        

class ShareTripView(APIView):
    def post(self, request, trip_id):
        user_id = request.data.get("user_id")

        if not user_id:
            return Response({
                "success": False,
                "error": "user_id required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            result = trip_service.share_trip(trip_id, user_id)  # ✅ FIXED

            return Response({
                "success": True,
                "data": result
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
class DeleteTripView(APIView):
    def delete(self, request, trip_id):
        try:
            result = trip_service.delete_trip(trip_id)
            return Response({
                "success": True,
                "data": result
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
class GetUserTripsView(APIView):
    def get(self, request, user_id):
        try:
            trips = trip_service.get_user_trips(user_id)
            return Response({
                "success": True,
                "data": trips
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
class GetSharedUsersView(APIView):
    def get(self, request, trip_id):
        try:
            users = trip_service.get_shared_users(trip_id)
            return Response({
                "success": True,
                "data": users
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
class RemoveSharedUserView(APIView):
    def delete(self, request, trip_id, user_id):
        try:
            result = trip_service.remove_shared_user(trip_id, user_id)

            return Response({
                "success": True,
                "data": result
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
            
    