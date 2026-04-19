from wardrobe.models.follow_model import Follow
from wardrobe.models.friend_request_model import FriendRequest
from wardrobe.models.style_match_model import StyleMatch
from wardrobe.repositories.interfaces.social_repository_interface import ISocialRepository

class PostgresSocialRepository(ISocialRepository):

    def follow_user(self, follower_id, following_id):
        return Follow.objects.get_or_create(
            follower_id=follower_id,
            following_id=following_id
        )

    def unfollow_user(self, follower_id, following_id):
        return Follow.objects.filter(
            follower_id=follower_id,
            following_id=following_id
        ).delete()

    def send_friend_request(self, data):
        return FriendRequest.objects.create(**data)

    def update_request_status(self, request_id, status):
        req = FriendRequest.objects.filter(id=request_id).first()
        if req:
            req.status = status
            req.save()
        return req

    def get_pending_requests(self, user_id):
        return FriendRequest.objects.filter(receiver_id=user_id, status='pending')

    def save_style_match(self, data):
        return StyleMatch.objects.create(**data)

    def get_user_matches(self, user_id):
        return StyleMatch.objects.filter(user1_id=user_id)
    