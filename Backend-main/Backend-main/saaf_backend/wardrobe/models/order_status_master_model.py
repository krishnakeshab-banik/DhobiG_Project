# models/order_status_master.py
from django.db import models

class OrderStatusMaster(models.Model):
    code = models.CharField(max_length=50)
    label = models.CharField(max_length=100)

    description_admin = models.TextField()
    description_customer = models.TextField()

    is_active = models.BooleanField(default=True)
    ordering = models.IntegerField()
    send_notification = models.BooleanField(default=False)