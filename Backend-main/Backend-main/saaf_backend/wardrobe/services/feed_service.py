from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class FeedService:
    feed_repo = RepositoryFactory.get_feed_repository()
    social_repo = RepositoryFactory.get_social_repository()

    @staticmethod
    def create_post(user_id, image, description, outfit_id=None):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "image": image},
            ["user_id", "image"]
        )

        if description:
            validate_string_length(description, "description", max_length=2000)

        if outfit_id is not None and not outfit_id:
            raise ValidationException("Invalid outfit_id")
        # 🔐 SECURITY END

        if not image:
            raise Exception("Image is required")
        
        post = FeedService.feed_repo.create_post({
            "user_id": user_id,
            "image": image,
            "description": description
        })

        if outfit_id:
            FeedService.feed_repo.attach_outfit({
                "post_id": post.id,
                "outfit_id": outfit_id
            })

        event_manager.notify({
            "event_type": "POST_CREATED",
            "user_id": str(user_id),
            "data": {
                "post_id": post.id,
                "has_outfit": bool(outfit_id)
            }
        })

        return post.id
    
    @staticmethod
    def get_post(user_id, post_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields({"post_id": post_id}, ["post_id"])
        # 🔐 SECURITY END

        if not post_id:
            raise Exception("Post ID is required")
        
        post = FeedService.feed_repo.get_post({
            "post_id": post_id
        })

        return post
    
    @staticmethod
    def get_feed(user_id, page=1, limit=10):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        if not isinstance(page, int) or page <= 0:
            raise ValidationException("Invalid page")

        if not isinstance(limit, int) or limit <= 0 or limit > 50:
            raise ValidationException("Invalid limit (max 50)")
        # 🔐 SECURITY END

        # Handle demo user specially
        if user_id == "demo":
            from wardrobe.api.views.frontend_views import get_demo_user
            user = get_demo_user()
            user_id = user.sso_id

        following = FeedService.social_repo.get_user_matches(user_id)
        user_ids = [f.user2_id for f in following] + [user_id]
        posts = FeedService.feed_repo.get_feed(user_ids, page, limit)

        event_manager.notify({
            "event_type": "FEED_VIEWED",
            "user_id": str(user_id),
            "data": {
                "page": page,
                "limit": limit,
                "posts_returned": len(posts)
            }
        })

        return [
            {
                "id": p.id,
                "image": p.image,
                "description": p.description
            }
            for p in posts
        ]
    
    @staticmethod
    def like_post(user_id, post_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields({"post_id": post_id}, ["post_id"])
        # 🔐 SECURITY END

        FeedService.feed_repo.like_post(user_id, post_id)

        event_manager.notify({
            "event_type": "LIKE_ADDED",
            "user_id": str(user_id),
            "data": {
                "post_id": post_id
            }
        })

        return {
            "success": True,
            "message": "Message Liked"
        }
    
    @staticmethod
    def unlike_post(user_id, post_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields({"post_id": post_id}, ["post_id"])
        # 🔐 SECURITY END

        FeedService.feed_repo.unlike_post(user_id, post_id)

        event_manager.notify({
            "event_type": "LIKE_REMOVED",
            "user_id": str(user_id),
            "data": {
                "post_id": post_id
            }
        })

        return {
            "success": True,
            "message": "Message Unliked"
        }
    
    @staticmethod
    def comment_post(user_id, post_id, text):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "post_id": post_id, "text": text},
            ["user_id", "post_id", "text"]
        )

        validate_string_length(text, "comment", max_length=1000)
        # 🔐 SECURITY END

        if not text:
            raise Exception("Comment cannot be empty")
        
        comment = FeedService.feed_repo.add_comment({
            "user_id": user_id,
            "post_id": post_id,
            "text": text
        })

        event_manager.notify({
            "event_type": "COMMENT_ADDED",
            "user_id": str(user_id),
            "data": {
                "post_id": post_id,
                "comment_id": getattr(comment, "id", None)
            }
        })

        return comment
    
    @staticmethod
    def delete_comment(user_id, comment_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields({"comment_id": comment_id}, ["comment_id"])
        # 🔐 SECURITY END

        if not comment_id:
            raise Exception("Cooment id is required")

        FeedService.feed_repo.delete_comment(comment_id, user_id)

        event_manager.notify({
            "event_type": "COMMENT_DELETED",
            "user_id": str(user_id),
            "data": {
                "comment_id": comment_id
            }
        })

        return {
            "success": True,
            "message": "Comment deleted"
        }