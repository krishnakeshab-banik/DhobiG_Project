from django.urls import path
from wardrobe.api.views.outfit_views import *

urlpatterns = [
    path("itinerary/<int:day_id>/", AssignOutfitView.as_view(), name='assign_outfit'),
    path("itinerary/<int:day_id>/get/", GetOutfitView.as_view(), name='get_outfit'),
    path("<int:outfit_id>/delete/", DeleteOutfitView.as_view(), name='delete_outfit'),
]
urlpatterns += [

    # Update outfit
    path("<int:outfit_id>/update/", UpdateOutfitView.as_view(), name='update_outfit'),

    # Add item to outfit
    path("<int:outfit_id>/items/add/", AddOutfitItemView.as_view(), name='add_outfit_item'),

    # Remove single outfit item
    path("items/<int:outfit_item_id>/delete/", RemoveOutfitItemView.as_view(), name='remove_outfit_item'),
]