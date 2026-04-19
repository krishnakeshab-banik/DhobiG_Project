from wardrobe.models.post_model import Post
from wardrobe.models.post_outfit_model import PostOutfit
from wardrobe.models.like_model import Like
from wardrobe.models.comment_model import Comment
from wardrobe.repositories.interfaces.feed_repository_interface import IFeedRepository

class PostgresFeedRepository(IFeedRepository):

    def create_post(self, data):
        return Post.objects.create(**data)
    
    def get_feed(self, user_ids, page=1, limit=10):
        offset = (page - 1)*limit
        return Post.objects.filter(user_id__in=user_ids).order_by('-created_at')[offset:offset + limit]
    
    def get_post(self, post_id):
        return Post.objects.filter(id=post_id).first()
    
    def attach_outfit(self, data):
        return PostOutfit.objects.create(**data)
    
    def like_post(self, user_id, post_id):
        return Like.objects.get_or_create(user_id=user_id, post_id=post_id)

    def unlike_post(self, user_id, post_id):
        return Like.objects.filter(user_id=user_id, post_id=post_id).delete()
    
    def add_comment(self, data):
        return Comment.objects.create(**data)
    
    def delete_comment(self, comment_id, user_id):
        return Comment.objects.filter(id=comment_id, user_id=user_id).delete()
    
    
