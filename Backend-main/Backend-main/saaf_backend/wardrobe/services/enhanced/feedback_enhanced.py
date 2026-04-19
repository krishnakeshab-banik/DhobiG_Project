from wardrobe.services.feedback_service import FeedbackService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def feedback_key(user_id):
    return f"feedback_recent:{user_id}"

def feedback_lock(user_id, outfit_id, notes):
    return f"feedback:{user_id}:{outfit_id}"


class SuperFeedbackService:

    # =========================
    # 📝 REQUEST FEEDBACK (SAFE)
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, outfit_id, notes=None: feedback_lock(user_id, outfit_id, notes))
    @atomic_with_lock
    @invalidate_cache(lambda user_id, outfit_id, notes=None: feedback_key(user_id))
    def request_feedback(user_id, outfit_id, notes=None):
        return FeedbackService.request_feedback(user_id, outfit_id, notes)


    # =========================
    # ⚡ GET RECENT FEEDBACK (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: feedback_key(user_id), ttl=300)
    def get_recent_feedback(user_id):
        return FeedbackService.get_recent_feedback(user_id)