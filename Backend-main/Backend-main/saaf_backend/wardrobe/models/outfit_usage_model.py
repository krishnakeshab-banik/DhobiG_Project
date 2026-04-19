from django.db import models

class OutfitUsage(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    outfit = models.ForeignKey('Outfit', on_delete=models.CASCADE)
    worn_date = models.DateField()
