from abc import ABC, abstractmethod

class IFeedbackRepository(ABC):

    @abstractmethod
    def request_feedback(self, data):
        pass

    @abstractmethod
    def get_recent_feedback(self, user_id):
        pass