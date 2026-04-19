from django.db import models
from .user_model import User
from .cloth_model import Cloth

class Favorite(models.Model):
    TYPE_CHOICES = [
        ('clothing', 'Clothing'),
        ('outfits', 'Outfits'),
        ('moodboards', 'Moodboards'),
        ('wishlist', 'Wishlist'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cloth = models.ForeignKey(Cloth, on_delete=models.CASCADE)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'cloth', 'type')

        