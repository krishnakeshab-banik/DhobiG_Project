from datetime import datetime
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.exceptions.custom_exceptions import ResourceNotFoundException
from wardrobe.repositories.interfaces.itinerary_repository_interface import IItineraryRepository
from wardrobe.repositories.interfaces.trip_repository_interface import ITripRepository
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    ValidationException
)

class ItineraryService:

    def __init__(self):
        self.repo: IItineraryRepository = RepositoryFactory.get_itinerary_repository()
        self.trip_repo: ITripRepository  = RepositoryFactory.get_trip_repository()

    # 🗓️ ADD DAY
    def add_day(self, trip_id, data):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "data": data}, ["trip_id", "data"])
        if not isinstance(data, dict):
            raise ValidationException("Invalid data format")

        validate_required_fields(data, ["date"])
        # 🔐 SECURITY END

        trip = self.trip_repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        date_str = data.get("date")
        if not date_str:
            raise Exception("Date is required")

        # 🔐 SECURITY START (safe parsing)
        try:
            date = datetime.fromisoformat(date_str).date()
        except:
            raise ValidationException("Invalid date format")
        # 🔐 SECURITY END

        if date < trip.start_date or date > trip.end_date:
            raise Exception("Date must be within trip range")

        existing = self.repo.find_by_date(trip_id, date)
        if existing:
            raise Exception("Itinerary for this date already exists")

        day_data = {
            "trip_id": trip_id,
            "date": date,
            "title": data.get("title"),
            "activity": data.get("activity")
        }

        day = self.repo.create_day(day_data)

        event_manager.notify({
            "event_type": "ITINERARY_DAY_ADDED",
            "user_id": str(trip.user_id),
            "data": {
                "trip_id": trip_id,
                "day_id": day.id,
                "date": str(date)
            }
        })

        return day

    # 📅 GET ALL DAYS
    def get_trip_days(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        trip = self.trip_repo.find_by_id(trip_id)
        if not trip:
            raise ResourceNotFoundException("Trip")

        # 🔐 SECURITY START
        validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        return self.repo.find_by_trip(trip_id)

    # ✏️ UPDATE DAY
    def update_day(self, day_id, update_data):

        # 🔐 SECURITY START
        validate_required_fields({"day_id": day_id, "update_data": update_data}, ["day_id", "update_data"])
        if not isinstance(update_data, dict):
            raise ValidationException("Invalid update data")
        # 🔐 SECURITY END

        day = self.repo.find_by_id(day_id)
        if not day:
            raise ResourceNotFoundException("Itinerary Day")

        # 🔐 SECURITY START
        validate_authenticated(day.trip.user_id)
        # 🔐 SECURITY END

        if "date" in update_data:
            # 🔐 SECURITY START (safe parsing)
            try:
                new_date = datetime.fromisoformat(update_data["date"])
            except:
                raise ValidationException("Invalid date format")
            # 🔐 SECURITY END

            trip = self.trip_repo.find_by_id(day.trip_id)

            if new_date < trip.start_date or new_date > trip.end_date:
                raise Exception("Date outside trip range")

        updated_day = self.repo.update_day(day_id, update_data)

        event_manager.notify({
            "event_type": "ITINERARY_DAY_UPDATED",
            "user_id": str(day.trip.user_id),
            "data": {
                "day_id": day_id,
                "trip_id": day.trip_id,
                "updated_fields": list(update_data.keys())
            }
        })

        return updated_day

    # ❌ DELETE DAY
    def delete_day(self, day_id):

        # 🔐 SECURITY START
        validate_required_fields({"day_id": day_id}, ["day_id"])
        # 🔐 SECURITY END

        day = self.repo.find_by_id(day_id)
        if not day:
            raise ResourceNotFoundException("Itinerary Day")

        # 🔐 SECURITY START
        validate_authenticated(day.trip.user_id)
        # 🔐 SECURITY END

        self.repo.delete_day(day_id)

        event_manager.notify({
            "event_type": "ITINERARY_DAY_DELETED",
            "user_id": str(day.trip.user_id),
            "data": {
                "day_id": day_id,
                "trip_id": day.trip_id
            }
        })

        return None
    
    def get_day(self, day_id):

        # 🔐 SECURITY START
        validate_required_fields({"day_id": day_id}, ["day_id"])
        # 🔐 SECURITY END

        day = self.repo.find_by_id(day_id)
        if not day:
            raise ResourceNotFoundException("Itinerary Day")

        # 🔐 SECURITY START
        validate_authenticated(day.trip.user_id)
        # 🔐 SECURITY END

        return day
    
    def reorder_days(self, trip_id, order):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id, "order": order}, ["trip_id", "order"])
        if not isinstance(order, list):
            raise ValidationException("Order must be a list")

        for item in order:
            if not isinstance(item, dict) or "id" not in item or "position" not in item:
                raise ValidationException("Invalid order format")
        # 🔐 SECURITY END

        trip = self.trip_repo.find_by_id(trip_id)

        # 🔐 SECURITY START
        if trip:
            validate_authenticated(trip.user_id)
        # 🔐 SECURITY END

        for item in order:
            self.repo.update_day(item["id"], {"position": item["position"]})

        event_manager.notify({
            "event_type": "ITINERARY_REORDERED",
            "user_id": str(trip.user_id) if trip else None,
            "data": {
                "trip_id": trip_id,
                "items_reordered": len(order)
            }
        })

    def clear_itinerary(self, trip_id):

        # 🔐 SECURITY START
        validate_required_fields({"trip_id": trip_id}, ["trip_id"])
        # 🔐 SECURITY END

        days = self.repo.find_by_trip(trip_id)

        # 🔐 SECURITY START
        if days:
            validate_authenticated(days[0].trip.user_id)
        # 🔐 SECURITY END

        user_id = str(days[0].trip.user_id) if days else None
        count = len(days)

        for d in days:
            self.repo.delete_day(d.id)

        event_manager.notify({
            "event_type": "ITINERARY_CLEARED",
            "user_id": user_id,
            "data": {
                "trip_id": trip_id,
                "days_removed": count
            }
        })

        return {"message": "Itinerary cleared"}