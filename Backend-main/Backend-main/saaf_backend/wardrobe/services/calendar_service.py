from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_owner,
    validate_required_fields,
    validate_string_length
)

class CalendarService:
    repo = RepositoryFactory.get_calendar_repository()

    @staticmethod
    def create_event(data):
        # 🔐 SECURITY START
        validate_required_fields(data, ["external_id", "user_id", "title"])
        validate_authenticated(data.get("user_id"))
        validate_string_length(data.get("external_id"), "external_id")
        validate_string_length(data.get("title"), "title")
        # 🔐 SECURITY END

        existing = CalendarService.repo.get_event_by_external_id(data["external_id"])
        if existing:
            return existing.id 
        
        event = CalendarService.repo.create_event(data)

        event_manager.notify({
            "event_type": "CALENDAR_EVENT_CREATED",
            "user_id": str(data.get("user_id")),
            "data": {
                "event_id": event.id,
                "external_id": data.get("external_id"),
                "title": data.get("title")
            }
        })

        return event.id 
    
    @staticmethod
    def get_user_events(user_id):
        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        events = CalendarService.repo.get_user_events(user_id)

        event_manager.notify({
            "event_type": "CALENDAR_EVENTS_VIEWED",
            "user_id": str(user_id),
            "data": {
                "count": len(events)
            }
        })

        return [
            {
                "id": e.id,
                "title": e.title,
                "start_time": e.start_time,
                "end_time": e.end_time,
                "external_id": e.external_id
            }
            for e in events
        ]

    @staticmethod
    def sync_event(user_id, event_data):
        # 🔐 SECURITY START
        validate_authenticated(user_id)
        validate_required_fields(event_data, ["external_id"])
        validate_string_length(event_data.get("external_id"), "external_id")
        # 🔐 SECURITY END

        existing = CalendarService.repo.get_event_by_external_id(
            event_data["external_id"]
        )

        if existing:
            return existing.id 
        
        event_data["user_id"] = user_id
        event = CalendarService.repo.create_event(event_data)

        event_manager.notify({
            "event_type": "CALENDAR_EVENT_SYNCED",
            "user_id": str(user_id),
            "data": {
                "event_id": event.id,
                "external_id": event_data.get("external_id")
            }
        })

        return event.id 
    
    @staticmethod
    def get_user_schedule(user_id):
        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        events = CalendarService.repo.get_user_events(user_id)

        result = []
        for event in events:
            suggestions = CalendarService.repo.get_event_suggestions(event.id)
            result.append({
                "event": event.title,
                "time": event.start_time,
                "suggestions": [
                    {
                        "outfit_id": s.outfit.id,
                        "confidence": s.confidence_score
                    }
                    for s in suggestions
                ]
            })

        event_manager.notify({
            "event_type": "USER_SCHEDULE_VIEWED",
            "user_id": str(user_id),
            "data": {
                "events_count": len(events)
            }
        })

        return result
    
    @staticmethod
    def save_outfit_suggestion(event_id, outfit_id, confidence):
        # 🔐 SECURITY START
        validate_required_fields(
            {"event_id": event_id, "outfit_id": outfit_id, "confidence": confidence},
            ["event_id", "outfit_id", "confidence"]
        )
        # 🔐 SECURITY END

        suggestion = CalendarService.repo.save_outfit_suggestion({
            "event_id": event_id,
            "outfit_id": outfit_id,
            "confidence_score": confidence
        })

        event = CalendarService.repo.get_event_by_external_id if False else None

        event_manager.notify({
            "event_type": "OUTFIT_SUGGESTION_SAVED",
            "user_id": None,
            "data": {
                "event_id": event_id,
                "outfit_id": outfit_id,
                "confidence": confidence
            }
        })

        return suggestion
    
    @staticmethod
    def get_event_suggestions(event_id):
        # 🔐 SECURITY START
        validate_required_fields({"event_id": event_id}, ["event_id"])
        # 🔐 SECURITY END

        suggestions = CalendarService.repo.get_event_suggestions(event_id)

        event_manager.notify({
            "event_type": "EVENT_SUGGESTIONS_VIEWED",
            "user_id": None,
            "data": {
                "event_id": event_id,
                "count": len(suggestions)
            }
        })

        return [
            {
                "id": s.id,
                "outfit_id": s.outfit.id,
                "created_at": s.created_at
            }
            for s in suggestions
        ]