from wardrobe.models.outfit_recommendation_model import OutfitRecommendation
from wardrobe.repositories.interfaces.recommendation_repository_interface import IRecommendationRepository

class PostgresRecommendationRepository(IRecommendationRepository):

    def save_recommendation(self, data):
        return OutfitRecommendation.objects.create(**data)
    
    def get_user_recommendations(self, user_id):
        return OutfitRecommendation.objects.filter(user_id=user_id).order_by('-created_at')