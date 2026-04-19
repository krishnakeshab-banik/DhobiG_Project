from django.db import models
from wardrobe.models.itinerary_model import ItineraryDay

class Outfit(models.Model):
    itinerary_day = models.OneToOneField(ItineraryDay, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class OutfitItem(models.Model):
    outfit = models.ForeignKey(Outfit, on_delete=models.CASCADE)
    cloth = models.ForeignKey('Cloth', on_delete=models.CASCADE)
    class Meta:
        unique_together = ('outfit', 'cloth')

