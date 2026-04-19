from django.urls import path
from wardrobe.api.views.trip_views import *

urlpatterns = [

    # =========================
    # 🚀 CREATE TRIP
    # =========================
    path("", CreateTripView.as_view(), name='create_trip'),

    # =========================
    # 📄 SINGLE TRIP
    # =========================
    path("<int:trip_id>/", GetTripView.as_view(), name='get_trip'),
    path("<int:trip_id>/update/", UpdateTripView.as_view(), name='update_trip'),
    path("<int:trip_id>/delete/", DeleteTripView.as_view(), name='delete_trip'),

    # =========================
    # 🤝 SHARING
    # =========================
    path("<int:trip_id>/share/", ShareTripView.as_view(), name='share_trip'),
    path("<int:trip_id>/shared-users/", GetSharedUsersView.as_view(), name='get_shared_users'),
    path("<int:trip_id>/remove-user/<str:user_id>/", RemoveSharedUserView.as_view(), name='remove_shared_user'),

    # =========================
    # 👤 USER TRIPS
    # =========================
    path("user/<str:user_id>/", GetUserTripsView.as_view(), name='get_user_trips'),
]