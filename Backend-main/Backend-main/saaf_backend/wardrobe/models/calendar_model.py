from django.db import models

class CalendarEvent(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE, db_index=True)
    external_id = models.CharField(max_length=255, unique=True, db_index=True)  # ✅ FIXED
    title = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)