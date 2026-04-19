from django.db import models

class StyleFeedback(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    outfit = models.ForeignKey('Outfit', on_delete=models.CASCADE)
    rating = models.FloatField(null=True, blank=True)
    feedback_text = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)