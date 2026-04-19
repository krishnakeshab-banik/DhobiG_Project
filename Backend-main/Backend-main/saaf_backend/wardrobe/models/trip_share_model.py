from django.db import models
from wardrobe.models.trip_model import Trip
from wardrobe.models.user_model import User

class TripShare(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    shared_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('trip', 'user')

