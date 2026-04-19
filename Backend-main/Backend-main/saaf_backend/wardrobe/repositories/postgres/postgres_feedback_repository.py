from wardrobe.models.style_feedback_model import StyleFeedback
from wardrobe.repositories.interfaces.feedback_repository_interface import IFeedbackRepository

class PostgresFeedbackRepository(IFeedbackRepository):

    def request_feedback(self, data):
        return StyleFeedback.objects.create(**data)
    
    def get_recent_feedback(self, user_id):
        return StyleFeedback.objects.filter(user_id=user_id).order_by('-created_at')
    
    