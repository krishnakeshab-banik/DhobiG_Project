# from wardrobe.repositories.postgres.postgres_social_repository import PostgresSocialRepository
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class SocialService:

    repo = RepositoryFactory.get_social_repository()

    @staticmethod
    def follow_user(follower_id, following_id):

        # 🔐 SECURITY START
        validate_authenticated(follower_id)

        validate_required_fields(
            {"follower_id": follower_id, "following_id": following_id},
            ["follower_id", "following_id"]
        )
        # 🔐 SECURITY END

        if follower_id == following_id:
            raise Exception("Cannot follow yourself")
        
        result = SocialService.repo.follow_user(follower_id, following_id)

        event_manager.notify({
            "event_type": "FOLLOW_USER",
            "user_id": str(follower_id),
            "data": {
                "following_id": following_id
            }
        })

        return result
    
    @staticmethod
    def unfollow_user(follower_id, following_id):

        # 🔐 SECURITY START
        validate_authenticated(follower_id)

        validate_required_fields(
            {"follower_id": follower_id, "following_id": following_id},
            ["follower_id", "following_id"]
        )
        # 🔐 SECURITY END

        result = SocialService.repo.unfollow_user(follower_id, following_id)

        event_manager.notify({
            "event_type": "UNFOLLOW_USER",
            "user_id": str(follower_id),
            "data": {
                "unfollowed_id": following_id
            }
        })

        return result
    
    @staticmethod
    def send_friend_request(sender_id, reciever_id):

        # 🔐 SECURITY START
        validate_authenticated(sender_id)

        validate_required_fields(
            {"sender_id": sender_id, "reciever_id": reciever_id},
            ["sender_id", "reciever_id"]
        )
        # 🔐 SECURITY END

        if sender_id == reciever_id:
            raise Exception("Cannot send request to yourself.")
        
        request = SocialService.repo.send_friend_request({
            "sender_id": sender_id,
            "reciever_id": reciever_id
        })

        event_manager.notify({
            "event_type": "FRIEND_REQUEST_SENT",
            "user_id": str(sender_id),
            "data": {
                "reciever_id": reciever_id,
                "request_id": getattr(request, "id", None)
            }
        })

        return request
    
    @staticmethod
    def respond_request(request_id, status):

        # 🔐 SECURITY START
        validate_required_fields(
            {"request_id": request_id, "status": status},
            ["request_id", "status"]
        )

        validate_string_length(status, "status", max_length=20)

        valid_status = ["accepted", "declined", "pending"]
        if status not in valid_status:
            raise ValidationException("Invalid status")
        # 🔐 SECURITY END

        request = SocialService.repo.update_request_status(request_id, status)

        sender_id = getattr(request, "sender_id", None)

        event_manager.notify({
            "event_type": "FRIEND_REQUEST_RESPONDED",
            "user_id": str(sender_id) if sender_id else None,
            "data": {
                "request_id": request_id,
                "status": status
            }
        })

        return request
    
    @staticmethod
    def get_pending_requests(user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        return SocialService.repo.get_pending_requests(user_id)