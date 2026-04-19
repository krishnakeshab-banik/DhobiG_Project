from django.db import models
from wardrobe.models.post_model import Post

class PostOutfit(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    outfit = models.ForeignKey('Outfit', on_delete=models.CASCADE)
