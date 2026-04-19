# models/cloth_status_history.py

from django.db import models
class ClothStatusHistory(models.Model):
    cloth = models.ForeignKey('Cloth', on_delete=models.CASCADE)

    status = models.CharField(max_length=50)
    changed_at = models.DateTimeField(auto_now_add=True)