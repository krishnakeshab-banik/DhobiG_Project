from wardrobe.models.trip_model import Trip
from wardrobe.models.trip_share_model import TripShare


class PostgresTripRepository:

    def create_trip(self, data):
        return Trip.objects.create(**data)
    
    def find_by_id(self, trip_id):
        return Trip.objects.filter(id=trip_id).first()
    
    def update_trip(self, trip_id, update_data):
        Trip.objects.filter(id=trip_id).update(**update_data)
        return self.find_by_id(trip_id)

    def delete_trip(self, trip_id):
        return Trip.objects.filter(id=trip_id).delete()
    
    def find_by_user(self, user_id):
        return list(Trip.objects.filter(user_id=user_id))
    
    def create_share(self, trip_id, user_id):
        return TripShare.objects.create(trip_id=trip_id, user_id=user_id)
    
    def get_shared_users(self, trip_id):
        return list(TripShare.objects.filter(trip_id=trip_id))
    
    def remove_share(self, trip_id, user_id):
        return TripShare.objects.filter(trip_id=trip_id, user_id=user_id).delete()