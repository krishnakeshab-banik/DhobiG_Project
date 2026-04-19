import redis
from django.db import transaction
from functools import wraps
import time

redis_client = redis.Redis(host='localhost', port=6379, db=0)

# =========================
# 🔒 REDIS DISTRIBUTED LOCK
# =========================
from django.conf import settings

def redis_lock(key, timeout=5):
    def decorator(func):
        def wrapper(*args, **kwargs):

            # 🔥 skip Redis if disabled
            if getattr(settings, "DISABLE_REDIS", True):
                return func(*args, **kwargs)

            lock_key = f"lock:{key(*args, **kwargs)}"
            acquired = redis_client.set(lock_key, "1", nx=True, ex=timeout)

            if not acquired:
                raise Exception("Resource is locked")

            try:
                return func(*args, **kwargs)
            finally:
                redis_client.delete(lock_key)

        return wrapper
    return decorator


# =========================
# 🔐 DB TRANSACTION + LOCK
# =========================
def atomic_with_lock(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with transaction.atomic():
            return func(*args, **kwargs)
    return wrapper