from django.urls import path
from wardrobe.api.views.itinerary_views import *

urlpatterns = [
    path("trip/<int:trip_id>/", AddItineraryDayView.as_view(), name='add_itinerary_day'),
    path("trip/<int:trip_id>/all/", GetItineraryView.as_view(), name='get_itinerary'),
    path("<int:day_id>/", UpdateItineraryView.as_view(), name='update_itinerary'),
    path("<int:day_id>/delete/", DeleteItineraryView.as_view(), name='delete_itinerary'),
]
urlpatterns += [

    # Get specific day by date
    path("trip/<int:trip_id>/by-date/", GetDayByDateView.as_view(), name='get_day_by_date'),

    # Get single itinerary day by ID
    path("<int:day_id>/detail/", GetItineraryDayView.as_view(), name='get_itinerary_day'),
]