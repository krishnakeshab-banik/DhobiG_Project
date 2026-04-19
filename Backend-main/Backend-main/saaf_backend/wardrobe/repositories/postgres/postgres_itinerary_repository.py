from wardrobe.models.itinerary_model import ItineraryDay
from wardrobe.repositories.interfaces.itinerary_repository_interface import IItineraryRepository

class PostgresItineraryRepository(IItineraryRepository):

    def create_day(self, data):
        return ItineraryDay.objects.create(**data)

    def find_by_trip(self, trip_id):
        return list(ItineraryDay.objects.filter(trip_id=trip_id))

    def find_by_id(self, day_id):
        return ItineraryDay.objects.filter(id=day_id).first()

    def update_day(self, day_id, data):
        ItineraryDay.objects.filter(id=day_id).update(**data)
        return self.find_by_id(day_id)

    def delete_day(self, day_id):
        return ItineraryDay.objects.filter(id=day_id).delete()
    
    def find_by_date(self, trip_id, date):
        return ItineraryDay.objects.filter(trip_id=trip_id, date=date).first()