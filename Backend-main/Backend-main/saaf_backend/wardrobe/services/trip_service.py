from datetime import datetime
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

class TripService:
    def __init__(self):
        self.repo = RepositoryFactory.get_trip_repository()
        self.event_manager = event_manager

    def create_trip(self, user_id, data):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "data": data},
            ["user_id", "data"]
        )

        if not isinstance(data, dict):
            raise ValidationException("Invalid data format")

        validate_required_fields(
            data,
            ["startDate", "endDate", "title", "destination"]
        )

        validate_string_length(data.get("title"), "title", max_length=255)
        validate_string_length(data.get("destination"), "destination", max_length=255)

        try:
            start = datetime.fromisoformat(data["startDate"])
            end = datetime.fromisoformat(data["endDate"])
        except:
            raise ValidationException("Invalid date format")
        # 🔐 SECURITY END

        if start >= end:
            raise Exception("Invalid date range")
        
        if (end - start).days > 90:
            raise Exception("Trip too long")
        
        trip_data = {
            "user_id": user_id,
            "title": data["title"],
            "destination": data["destination"],
            "start_date": start,
            "end_date": end
        }

        trip = self.repo.create_trip(trip_data)

        self.event_manager.notify({
            "event_type": "TRIP_CREATED",
            "user_id": str(user_id),
            "data": {
                "trip_id": trip.id,
                "destination": trip.destination,
                "start_date": str(trip.start_date),
                "end_date": str(trip.end_date)
            }
        })

        return trip
    
    def get_trip(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        trip = self.repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END
        
        return trip
    
    def update_trip(self, trip_id, update_data):

        # 🔐 SECURITY START
        validate_required_fields(
            {"trip_id": trip_id, "update_data": update_data},
            ["trip_id", "update_data"]
        )

        if not isinstance(update_data, dict):
            raise ValidationException("Invalid update data")
        # 🔐 SECURITY END

        trip = self.repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END
        
        updated_trip = self.repo.update_trip(trip_id, update_data)

        self.event_manager.notify({
            "event_type": "TRIP_CREATED",
            "user_id": str(updated_trip.user_id),
            "data": {
                "trip_id": trip_id,
                "updated_fields": list(update_data.keys())
            }
        })

        return updated_trip
    
    def share_trip(self, trip_id, user_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "user_id": user_id}, ["trip_id", "user_id"])
        # 🔐 SECURITY END

        trip = self.repo.find_by_id(trip_id)

        # 🔐 SECURITY START
        if trip:
            validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        self.repo.create_share(trip_id, user_id)

        self.event_manager.notify({
            "event_type": "TRIP_SHARED",
            "user_id": str(trip.user_id) if trip else None,
            "data": {
                "trip_id": trip_id, 
                "shared_with": user_id
            }
        })
        return {"message": "Trip shared"}
    
    def delete_trip(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        trip = self.repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_trip(trip_id)

        self.event_manager.notify({
            "event_type": "TRIP_DELETED",
            "user_id": str(trip.user_id),
            "data": {
                "trip_id": trip_id
            }
        })
        return {
            "message": "Trip deleted successfully"
        }
    
    def get_user_trips(self, user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        trips = self.repo.find_by_user(user_id)
        return [
            {
                "id": trip.id,
                "title": trip.title,
                "destination": trip.destination,
                "start_date": trip.start_date,
                "end_date": trip.end_date
            }
            for trip in trips
        ]
    
    def get_shared_users(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        shares = self.repo.get_shared_users(trip_id)
        return [
            {
                "user_id": share.user_id
            }
            for share in shares
        ]
    
    def remove_shared_user(self, trip_id, user_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "user_id": user_id}, ["trip_id", "user_id"])
        # 🔐 SECURITY END

        trip = self.repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        self.repo.remove_share(trip_id, user_id)

        self.event_manager.notify({
            "event_type": "TRIP_UNSHARED",
            "user_id": str(trip.user_id),
            "data": {
                "trip_id": trip_id,
                "removed_user": user_id
            }
        })

        return {
            "message": "User removed from trip"
        }