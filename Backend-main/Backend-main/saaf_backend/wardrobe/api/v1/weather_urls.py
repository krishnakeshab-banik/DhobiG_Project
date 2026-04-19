from django.urls import path

# Weather cache (single API)
from wardrobe.api.views.weather_views import GetWeatherView

# Weather forecast (trip based)
from wardrobe.api.views.weather_forecast_views import (
    GetTripWeatherView,
    BulkCreateForecastView,
    GetStoredForecastView,
    GetForecastByDateView,
    UpdateForecastView,
    DeleteTripForecastView
)

urlpatterns = [

    # =========================
    # 🌦️ WEATHER CACHE
    # =========================
    path("current/", GetWeatherView.as_view(), name="get-weather"),

    # =========================
    # 📅 TRIP WEATHER FORECAST
    # =========================
    path("trip/", GetTripWeatherView.as_view(), name="get-trip-weather"),
    path("bulk-create/", BulkCreateForecastView.as_view(), name="bulk-create-forecast"),
    path("stored/", GetStoredForecastView.as_view(), name="get-stored-forecast"),
    path("by-date/", GetForecastByDateView.as_view(), name="get-forecast-by-date"),
    path("update/", UpdateForecastView.as_view(), name="update-forecast"),
    path("delete/", DeleteTripForecastView.as_view(), name="delete-trip-forecast"),
]