import datetime
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class UserService:

    repo = RepositoryFactory.get_user_repository()
    
    @staticmethod
    def create_user(name, phone, room_id, email, bed_number):

        # 🔐 SECURITY START
        validate_required_fields(
            {"name": name, "phone": phone, "room_id": room_id, "email": email, "bed_number": bed_number},
            ["name", "phone", "room_id", "email", "bed_number"]
        )

        validate_string_length(name, "name", max_length=255)
        validate_string_length(phone, "phone", max_length=20)

        if not isinstance(room_id, (int, str)):
            raise ValidationException("Invalid room_id")
        # 🔐 SECURITY END

        user_data = {
            "name": name,
            "phone": phone,
            "room_id": room_id,
            "email": email,   # temporary fix
            "password": "test123"          # temporary fix
        }

        user = UserService.repo.create_user(user_data)

        event_manager.notify({
            "event_type": "USER_CREATED",
            "user_id": str(user.sso_id),
            "data": {
                "room_id": room_id,
                "name": name
            }
        })

        return {
            "user_id": user.sso_id,
            "name": user.name,
            "phone": user.phone,
            "room_id": user.room_id
        }


    @staticmethod
    def get_user_profile(user_id):

        # 🔐 SECURITY START
        validate_required_fields({"user_id": user_id}, ["user_id"])
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        user = UserService.repo.find_by_id(user_id)

        if not user:
            raise ResourceNotFoundException("User")

        return {
            "user_id": user.sso_id,
            "name": user.name,
            "phone": user.phone,
            "room_id": user.room_id
        }


    @staticmethod
    def get_roommates(room_id):

        # 🔐 SECURITY START
        validate_required_fields({"room_id": room_id}, ["room_id"])
        # 🔐 SECURITY END

        users = UserService.repo.find_by_room(room_id)

        result = []

        for user in users:
            result.append({
                "user_id": user.sso_id,
                "name": user.name,
                "phone": user.phone
            })

        return result