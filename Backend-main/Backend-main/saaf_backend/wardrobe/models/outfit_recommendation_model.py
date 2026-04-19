from django.db import models

class OutfitRecommendation(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    base_outfit = models.ForeignKey('Outfit', on_delete=models.CASCADE)
    recommended_items = models.JSONField()
    confidence_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'base_outfit')  # ✅ FIXED

    