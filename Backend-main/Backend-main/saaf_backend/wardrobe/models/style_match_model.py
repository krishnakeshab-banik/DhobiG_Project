from django.db import models

class StyleMatch(models.Model):
    user1 = models.ForeignKey('User', on_delete=models.CASCADE, related_name='matches1')
    user2 = models.ForeignKey('User', on_delete=models.CASCADE, related_name='matches2')
    match_percentage = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user1', 'user2')  # ✅ FIXED

    