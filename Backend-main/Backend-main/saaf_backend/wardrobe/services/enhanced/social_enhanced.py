from wardrobe.services.social_service import SocialService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def follow_lock(follower_id, following_id):
    return f"follow:{follower_id}:{following_id}"

def friend_request_lock(sender_id, receiver_id):
    return f"friend_req:{sender_id}:{receiver_id}"

def request_lock(request_id, *args):
    return f"request:{request_id}"

def pending_key(user_id):
    return f"pending_requests:{user_id}"


class SuperSocialService:

    # =========================
    # 🔒 FOLLOW USER
    # =========================
    @staticmethod
    @redis_lock(lambda follower_id, following_id: follow_lock(follower_id, following_id))
    @atomic_with_lock
    def follow_user(follower_id, following_id):
        return SocialService.follow_user(follower_id, following_id)

    # =========================
    # 🔒 UNFOLLOW USER
    # =========================
    @staticmethod
    @redis_lock(lambda follower_id, following_id: follow_lock(follower_id, following_id))
    @atomic_with_lock
    def unfollow_user(follower_id, following_id):
        return SocialService.unfollow_user(follower_id, following_id)

    # =========================
    # 🔒 SEND FRIEND REQUEST
    # =========================
    @staticmethod
    @redis_lock(lambda sender_id, receiver_id: friend_request_lock(sender_id, receiver_id))
    @atomic_with_lock
    @invalidate_cache(lambda sender_id, receiver_id: pending_key(receiver_id))
    def send_friend_request(sender_id, receiver_id):
        return SocialService.send_friend_request(sender_id, receiver_id)

    # =========================
    # 🔒 RESPOND REQUEST
    # =========================
    @staticmethod
    @redis_lock(lambda request_id, status: request_lock(request_id))
    @atomic_with_lock
    def respond_request(request_id, status):
        request = SocialService.respond_request(request_id, status)

        # invalidate both users' pending cache
        from django.core.cache import cache
        sender = getattr(request, "sender_id", None)
        receiver = getattr(request, "reciever_id", None)

        if sender:
            cache.delete(pending_key(sender))
        if receiver:
            cache.delete(pending_key(receiver))

        return request

    # =========================
    # ⚡ GET PENDING REQUESTS
    # =========================
    @staticmethod
    @cache_response(lambda user_id: pending_key(user_id), ttl=300)
    def get_pending_requests(user_id):
        return SocialService.get_pending_requests(user_id)