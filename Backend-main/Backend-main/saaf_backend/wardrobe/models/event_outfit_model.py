from django.db import models
from wardrobe.models.calendar_model import CalendarEvent

class EventOutfitSuggestion(models.Model):
    event = models.ForeignKey(CalendarEvent, on_delete=models.CASCADE)
    outfit = models.ForeignKey('Outfit', on_delete=models.CASCADE)
    confidence_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('event', 'outfit')  # ✅ FIXED

