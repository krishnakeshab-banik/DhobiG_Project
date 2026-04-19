## --------------------------- Code Below Added in Fifth Iteration ---------------------
# wardrobe/models/cloth_model.py

from django.db import models
from .user_model import User

# models/cloth.py

class Cloth(models.Model):
    STATUS_CHOICES = [
        ('in_basket', 'In Basket'),
        ('pre_booked', 'Pre Booked'),
        ('delivered', 'Delivered'),
        ('removed', 'Removed'),
    ]

    sso_id = models.ForeignKey('User', on_delete=models.CASCADE)

    cloth_type = models.ForeignKey('ClothType', on_delete=models.CASCADE)
    category_id = models.IntegerField(null=True, blank=True)

    barcode_id = models.CharField(max_length=255, unique=True)

    compulsory_image_path = models.TextField()
    optional_image_paths = models.JSONField(null=True, blank=True)

    metadata = models.JSONField(null=True, blank=True)

    status = models.CharField(max_length=50, choices=STATUS_CHOICES)

    basket = models.ForeignKey('Basket', on_delete=models.SET_NULL, null=True, blank=True)
    order_id = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)