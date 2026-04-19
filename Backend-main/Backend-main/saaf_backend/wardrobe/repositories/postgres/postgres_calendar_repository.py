from wardrobe.models.calendar_model import CalendarEvent
from wardrobe.models.event_outfit_model import EventOutfitSuggestion

class PostgresCalendarRepository:
    
    def create_event(self, data):
        return CalendarEvent.objects.create(**data)
    
    def get_user_events(self, user_id):
        return CalendarEvent.objects.filter(user_id=user_id)
    
    def get_event_by_external_id(self, external_id):
        return CalendarEvent.objects.filter(external_id=external_id).first()
    
    def save_outfit_suggestion(self, data):
        return EventOutfitSuggestion.objects.create(**data)
    
    def get_event_suggestions(self, event_id):
        return EventOutfitSuggestion.objects.filter(event_id=event_id).select_related('outfit')
    
    