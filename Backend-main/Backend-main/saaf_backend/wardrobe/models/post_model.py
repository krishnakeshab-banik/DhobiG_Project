from django.db import models

class Post(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    image = models.TextField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    