## -------------- Code Below Added in Order Model --------------
# wardrobe/models/order_model.py

# wardrobe/models/order_model.py

from django.db import models
# models/order.py

class Order(models.Model):
    custom_order_id = models.CharField(max_length=100)

    sso_id = models.UUIDField()

    pickup_date = models.DateTimeField()
    order_status = models.CharField(max_length=50)

    box_id = models.CharField(max_length=100, null=True, blank=True)
    mobile_number = models.CharField(max_length=20)
    delivery_pin = models.CharField(max_length=10)

    # frozen snapshot
    student_name = models.CharField(max_length=255)
    registration_number = models.CharField(max_length=100)
    college_name = models.CharField(max_length=255)
    course_name = models.CharField(max_length=255)
    department_name = models.CharField(max_length=255)
    current_year = models.CharField(max_length=50)
    academic_year = models.CharField(max_length=50)
    hostel_name = models.CharField(max_length=255)
    room_number = models.CharField(max_length=50)
    bed_label = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)