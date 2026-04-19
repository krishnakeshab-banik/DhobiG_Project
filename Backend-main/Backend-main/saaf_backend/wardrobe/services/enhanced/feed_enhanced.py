from wardrobe.services.feed_service import FeedService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock

# =========================
# 🔑 KEYS
# =========================
def feed_key(user_id, page, limit):
    return f"feed:{user_id}:{page}:{limit}"

def post_key(post_id):
    return f"post:{post_id}"

def like_lock(user_id, post_id):
    return f"like:{user_id}:{post_id}"

def comment_lock(user_id, post_id):
    return f"comment:{user_id}:{post_id}"

def post_lock(user_id, image, description, outfit_id):
    return f"post_create:{user_id}"


class SuperFeedService:

    # =========================
    # 📝 CREATE POST
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, image, description, outfit_id=None: post_lock(user_id, image, description, outfit_id))
    @atomic_with_lock
    def create_post(user_id, image, description, outfit_id=None):
        result = FeedService.create_post(user_id, image, description, outfit_id)

        # invalidate feed cache
        from django.core.cache import cache
        cache.clear()  # simple strategy (can optimize later)

        return result


    # =========================
    # 👀 GET POST (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id, post_id: post_key(post_id), ttl=300)
    def get_post(user_id, post_id):
        return FeedService.get_post(user_id, post_id)


    # =========================
    # 📱 GET FEED (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id, page=1, limit=10: feed_key(user_id, page, limit), ttl=120)
    def get_feed(user_id, page=1, limit=10):
        return FeedService.get_feed(user_id, page, limit)


    # =========================
    # ❤️ LIKE POST
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, post_id: like_lock(user_id, post_id))
    @atomic_with_lock
    def like_post(user_id, post_id):
        result = FeedService.like_post(user_id, post_id)

        from django.core.cache import cache
        cache.delete(post_key(post_id))

        return result


    # =========================
    # 💔 UNLIKE POST
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, post_id: like_lock(user_id, post_id))
    @atomic_with_lock
    def unlike_post(user_id, post_id):
        result = FeedService.unlike_post(user_id, post_id)

        from django.core.cache import cache
        cache.delete(post_key(post_id))

        return result


    # =========================
    # 💬 COMMENT
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, post_id, text: comment_lock(user_id, post_id))
    @atomic_with_lock
    def comment_post(user_id, post_id, text):
        result = FeedService.comment_post(user_id, post_id, text)

        from django.core.cache import cache
        cache.delete(post_key(post_id))

        return result


    # =========================
    # ❌ DELETE COMMENT
    # =========================
    @staticmethod
    @redis_lock(lambda user_id, comment_id: f"comment:{comment_id}")
    @atomic_with_lock
    def delete_comment(user_id, comment_id):
        return FeedService.delete_comment(user_id, comment_id)