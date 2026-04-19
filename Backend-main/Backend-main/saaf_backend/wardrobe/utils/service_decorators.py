from functools import wraps
from django.core.cache import cache
from django.db import transaction
from wardrobe.utils.cache_analytics import track_cache_hit, track_cache_miss
# =========================
# 🔁 CACHE DECORATOR
# =========================

def cache_response(key_builder, ttl=300):
    def decorator(func):
        def wrapper(*args, **kwargs):
            key = key_builder(*args, **kwargs)

            data = cache.get(key)
            if data is not None:
                track_cache_hit(key)
                return data

            track_cache_miss(key)

            result = func(*args, **kwargs)
            cache.set(key, result, ttl)
            return result

        return wrapper
    return decorator


# =========================
# 🧹 CACHE INVALIDATION
# =========================
def invalidate_cache(key_builder):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            key = key_builder(*args, **kwargs)
            cache.delete(key)
            return result
        return wrapper
    return decorator


# =========================
# 🔐 ATOMIC TRANSACTION
# =========================
def atomic_operation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with transaction.atomic():
            return func(*args, **kwargs)
    return wrapper