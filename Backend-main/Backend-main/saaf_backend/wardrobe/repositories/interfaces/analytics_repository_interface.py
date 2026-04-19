from abc import ABC, abstractmethod

class IAnalyticsRepository(ABC):

    @abstractmethod
    def log_outfit_usage(self, data):
        pass

    @abstractmethod
    def get_user_usage(self, user_id):
        pass