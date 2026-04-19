# from wardrobe.repositories.postgres.postgres_feedback_repository import PostgresFeedbackRepository
from wardrobe.factories.repository_factory import RepositoryFactory

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class FeedbackService:

    repo = RepositoryFactory.get_feedback_repository()

    @staticmethod
    def request_feedback(user_id, outfit_id, notes=None):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {"user_id": user_id, "outfit_id": outfit_id},
            ["user_id", "outfit_id"]
        )

        if notes is not None:
            validate_string_length(notes, "notes", max_length=2000)
        # 🔐 SECURITY END

        return FeedbackService.repo.request_feedback({
            "user_id" : user_id,
            "outfit_id" : outfit_id,
            "feedback_text" : notes
        })
    
    @staticmethod
    def get_recent_feedback(user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        return FeedbackService.repo.get_recent_feedback(user_id)