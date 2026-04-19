from django.db import models
from wardrobe.models.trip_model import Trip

class ItineraryDay(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    date = models.DateField()
    title = models.CharField(max_length=255)
    activity = models.TextField()
    created_at =models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('trip', 'date')
    

        