## --------------------- Code Below Added in Fifth Iteration ------------------------

# wardrobe/models/basket_model.py
import uuid
from django.db import models
from .user_model import User
# models/basket.py

class Basket(models.Model):
    basket_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sso_id = models.ForeignKey('User', on_delete=models.CASCADE)

    status = models.CharField(max_length=20)  # open / closed
    order_id = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)