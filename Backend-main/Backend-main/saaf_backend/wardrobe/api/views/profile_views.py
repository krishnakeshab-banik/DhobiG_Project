import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.services.user_service import UserService
from wardrobe.services.enhanced.user_enhanced import SuperUserService
## ----------------------- Code Below Added in Third Iteration ----------------------------------

## Create User View API
class CreateUserView(APIView):

    def post(self, request):

        name = request.data.get("name")
        phone = request.data.get("phone")
        room_id = request.data.get("room_id")
        email = request.data.get("email")
        bed_number = request.data.get("bed_number")

        if not name or not phone or not room_id or not email or not bed_number:
            return Response({
                "success": False,
                "error": "name, phone and room_id required"
            }, status=status.HTTP_400_BAD_REQUEST)

        user = SuperUserService.create_user(
            name, phone, room_id, email, bed_number
        )

        return Response({
            "success": True,
            "data": user
        }, status=status.HTTP_201_CREATED)
    

## User Profile View API
class ProfileView(APIView):
    def get(self, request, user_id):
        try:
            profile = SuperUserService.get_user_profile(user_id)

            return Response({
                "success": True,
                "data": profile
            }, status=200)

        except ResourceNotFoundException:
            return Response({
                "success": False,
                "error": "User not found"
            }, status=404)

## Roommates View API 
class RoommatesView(APIView):
    def get(self, request):
        room_id = request.query_params.get("room_id")
        if not room_id:
            return Response({
                "success": False,
                "error": "room_id required"
            }, status=400)
        
        users = SuperUserService.get_roommates(room_id)
        return Response({
                "success": True,
                "data": users
            },
            status=status.HTTP_200_OK
        )