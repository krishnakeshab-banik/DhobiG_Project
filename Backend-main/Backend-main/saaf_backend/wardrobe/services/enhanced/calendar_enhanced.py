from wardrobe.services.calendar_service import CalendarService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def events_key(user_id):
    return f"calendar_events:{user_id}"

def schedule_key(user_id):
    return f"user_schedule:{user_id}"

def suggestions_key(event_id):
    return f"event_suggestions:{event_id}"

def external_lock(data):
    return f"calendar_ext:{data.get('external_id')}"

def event_lock(event_id, *args):
    return f"event:{event_id}"


class SuperCalendarService:

    # =========================
    # 📅 CREATE EVENT
    # =========================
    @staticmethod
    @redis_lock(lambda data: external_lock(data))
    @atomic_with_lock
    @invalidate_cache(lambda data: events_key(data.get("user_id")))
    def create_event(data):
        return CalendarService.create_event(data)


    # =========================
    # 🔄 SYNC EVENT (CRITICAL)
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, event_data: external_lock(event_data))
    @atomic_with_lock
    @invalidate_cache(lambda user_id, event_data: events_key(user_id))
    def sync_event(user_id, event_data):
        return CalendarService.sync_event(user_id, event_data)


    # =========================
    # ⚡ GET EVENTS (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: events_key(user_id), ttl=300)
    def get_user_events(user_id):
        return CalendarService.get_user_events(user_id)


    # =========================
    # 📊 GET SCHEDULE (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: schedule_key(user_id), ttl=300)
    def get_user_schedule(user_id):
        return CalendarService.get_user_schedule(user_id)


    # =========================
    # 💡 SAVE SUGGESTION
    # =========================
    @staticmethod
    @redis_lock(lambda event_id, outfit_id, confidence: event_lock(event_id))
    @atomic_with_lock
    @invalidate_cache(lambda event_id, outfit_id, confidence: suggestions_key(event_id))
    def save_outfit_suggestion(event_id, outfit_id, confidence):
        return CalendarService.save_outfit_suggestion(event_id, outfit_id, confidence)


    # =========================
    # ⚡ GET SUGGESTIONS (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda event_id: suggestions_key(event_id), ttl=300)
    def get_event_suggestions(event_id):
        return CalendarService.get_event_suggestions(event_id)