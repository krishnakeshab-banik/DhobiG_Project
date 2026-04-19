# models/cloth_type.py
from django.db import models
class ClothType(models.Model):
    name = models.CharField(max_length=100)
    image = models.TextField(null=True, blank=True)
    genders = models.CharField(max_length=50, null=True, blank=True)

    counts_towards_college_limit = models.BooleanField(default=False)
    max_quantity = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.name