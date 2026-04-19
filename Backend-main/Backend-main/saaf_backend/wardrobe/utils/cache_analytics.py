from django.core.cache import cache


def safe_incr(key):
    try:
        cache.incr(key)
    except ValueError:
        # key doesn't exist → initialize
        cache.set(key, 1)


def track_cache_hit(key):
    safe_incr(f"analytics:hits:{key}")


def track_cache_miss(key):
    safe_incr(f"analytics:miss:{key}")


def get_cache_stats(key):
    hits = cache.get(f"analytics:hits:{key}") or 0
    miss = cache.get(f"analytics:miss:{key}") or 0

    return {
        "hits": hits,
        "miss": miss,
        "hit_ratio": hits / (hits + miss) if (hits + miss) > 0 else 0
    }