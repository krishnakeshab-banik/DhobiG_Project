from django.db import models

class FriendRequest(models.Model):
    sender = models.ForeignKey('User', on_delete=models.CASCADE, related_name='sent_requests')
    reciever = models.ForeignKey('User', on_delete=models.CASCADE, related_name='recieved_requests')
    status = models.CharField(max_length=20, default='pending') # accepted / declined
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('sender', 'reciever')