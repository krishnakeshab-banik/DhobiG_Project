from abc import ABC, abstractmethod

class ICalendarRepository(ABC):
    
    @abstractmethod
    def create_event(self, data):
        pass

    @abstractmethod
    def get_user_events(self, user_id):
        pass

    @abstractmethod
    def get_event_by_external_id(self, external_id):
        pass

    @abstractmethod
    def save_outfit_suggestion(self, data):
        pass

    @abstractmethod
    def get_event_suggestions(self, event_id):
        pass