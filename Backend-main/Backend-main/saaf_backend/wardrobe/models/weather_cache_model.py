from django.db import models

class WeatherCache(models.Model):
    location = models.CharField(max_length=255)
    date = models.DateField()
    temperature = models.FloatField()
    condition = models.CharField(max_length=50)
    cached_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('location', 'date')  # ✅ FIXED