from django.urls import path
from wardrobe.api.views.calendar_views import *

urlpatterns = [

    # Create event
    path("create/", CreateEventView.as_view(), name="create_event"),

    # Get all events for user
    path("", GetUserEventView.as_view(), name="get_user_events"),

    # Save outfit suggestion to event
    path("suggestions/save/", SaveOutfitSuggestionView.as_view(), name="save_outfit_suggestion"),

    # Get suggestions for event
    path("suggestions/", GetEventSuggestionsView.as_view(), name="get_event_suggestions"),

    # Sync external event (Google Calendar etc.)
    path("sync/", SyncEventView.as_view(), name="sync_event"),

    # Get full schedule
    path("schedule/", GetScheduleView.as_view(), name="get_schedule"),
]