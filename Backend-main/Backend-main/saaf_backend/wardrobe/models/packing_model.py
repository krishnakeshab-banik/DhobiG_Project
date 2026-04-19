from django.db import models
from wardrobe.models.trip_model import Trip

class PackingItem(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=50)
    quantity = models.IntegerField(default=1)
    is_packed = models.BooleanField(default=False)
    cloth = models.ForeignKey('Cloth', null=True, blank=True, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    