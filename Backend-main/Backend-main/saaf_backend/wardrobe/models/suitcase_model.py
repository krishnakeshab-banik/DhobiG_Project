from django.db import models
from wardrobe.models.trip_model import Trip
from wardrobe.models.packing_model import PackingItem

class SuitcaseItem(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, db_index=True)
    packing_item = models.ForeignKey(PackingItem, on_delete=models.CASCADE)

    x = models.IntegerField()
    y = models.IntegerField()
    slot = models.CharField(max_length=50)

    class Meta:
        unique_together = [
            ('trip', 'packing_item'),
            ('trip', 'slot')  # ✅ FIXED (CRITICAL)
        ]

        