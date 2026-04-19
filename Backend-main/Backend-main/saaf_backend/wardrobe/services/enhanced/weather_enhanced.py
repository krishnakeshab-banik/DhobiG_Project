from wardrobe.services.weather_service import WeatherForecastService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock
from wardrobe.utils.async_utils import run_parallel

# =========================
# 🔑 CACHE KEY
# =========================
def trip_key(trip_id):
    return f"trip_forecast:{trip_id}"

def trip_lock(trip_id, *args):
    return f"trip:{trip_id}"


class SuperWeatherForecastService:

    # =========================
    # ⚡ READ WITH CACHE + ANALYTICS
    # =========================
    @staticmethod
    @cache_response(lambda trip_id: trip_key(trip_id), ttl=600)
    def get_trip_forecast(trip_id):
        return WeatherForecastService.get_trip_forecast(trip_id)

    # =========================
    # 🚀 PARALLEL + LOCK + ATOMIC
    # =========================
    @staticmethod
    @redis_lock(lambda trip_id, destination, dates: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda trip_id, destination, dates: trip_key(trip_id))
    def generate_trip_forecast(trip_id, destination, dates):

        # ⚡ PARALLEL API CALLS
        tasks = []
        for date in dates:
            tasks.append((
                WeatherForecastService.generate_trip_forecast,
                (trip_id, destination, [date])
            ))

        run_parallel(tasks)

        return WeatherForecastService.get_trip_forecast(trip_id)

    # =========================
    # 🔐 SAFE UPDATE
    # =========================
    @staticmethod
    @redis_lock(lambda trip_id, date, update_data: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda trip_id, date, update_data: trip_key(trip_id))
    def update_forecast(trip_id, date, update_data):
        return WeatherForecastService.update_forecast(trip_id, date, update_data)

    # =========================
    # ❌ SAFE DELETE
    # =========================
    @staticmethod
    @redis_lock(lambda trip_id: trip_lock(trip_id))
    @atomic_with_lock
    @invalidate_cache(lambda trip_id: trip_key(trip_id))
    def delete_trip_forecast(trip_id):
        return WeatherForecastService.delete_trip_forecast(trip_id)