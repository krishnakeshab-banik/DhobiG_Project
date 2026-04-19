from abc import ABC, abstractmethod

class IRecommendationRepository(ABC):

    @abstractmethod
    def save_recommendation(self, data):
        pass

    @abstractmethod
    def get_user_recommendations(self, user_id):
        pass