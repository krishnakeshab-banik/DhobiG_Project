# models/order_status_history.py
from django.db import models

class OrderStatusHistory(models.Model):
    order = models.ForeignKey('Order', on_delete=models.CASCADE)
    status = models.ForeignKey('OrderStatusMaster', on_delete=models.CASCADE)

    changed_at = models.DateTimeField(auto_now_add=True)
    changed_by = models.CharField(max_length=100, null=True, blank=True)
    comment = models.TextField(null=True, blank=True)