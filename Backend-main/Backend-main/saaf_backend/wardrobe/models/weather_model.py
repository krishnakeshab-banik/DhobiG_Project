from django.db import models
from wardrobe.models.trip_model import Trip

class WeatherForecast(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    date = models.DateField()
    temperature = models.FloatField()
    condition = models.CharField(max_length=50)
    created_at =models.DateTimeField(auto_now_add=True)

    