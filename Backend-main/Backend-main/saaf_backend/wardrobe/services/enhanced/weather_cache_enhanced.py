from wardrobe.services.weather_cache_service import WeatherCacheService
from wardrobe.utils.service_decorators import cache_response
from wardrobe.utils.advanced_concurrency import redis_lock
from wardrobe.utils.cache_analytics import track_cache_hit, track_cache_miss

# =========================
# 🔑 CACHE KEY
# =========================
def weather_key(location, date):
    return f"weather:{location}:{date}"


def weather_lock(location, date):
    return f"weather:{location}:{date}"


class SuperWeatherCacheService:

    # =========================
    # ⚡ MULTI-LAYER CACHE + LOCK
    # =========================
    @staticmethod
    @redis_lock(lambda location, date: weather_lock(location, date), timeout=10)
    @cache_response(lambda location, date: weather_key(location, date), ttl=600)
    def get_weather(location, date):

        # 👉 call original service (unchanged)
        result = WeatherCacheService.get_weather(location, date)

        return result