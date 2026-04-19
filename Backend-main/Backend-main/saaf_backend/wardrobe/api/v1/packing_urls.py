from django.urls import path
from wardrobe.api.views.packing_views import *

urlpatterns = [
    path("generate/", GeneratePackingView.as_view(), name='generate_packing'),
    path("<int:trip_id>/", GetPackingView.as_view(), name='get_packing'),
    path("items/<int:item_id>/", UpdatePackingItemView.as_view(), name='update_packing_item'),
]
urlpatterns += [

    # Add item
    path("items/add/", AddPackingItemView.as_view(), name='add_packing_item'),

    # Get single item
    path("items/<int:item_id>/detail/", GetPackingItemView.as_view(), name='get_packing_item'),

    # Delete item
    path("items/<int:item_id>/delete/", DeletePackingItemView.as_view(), name='delete_packing_item'),

    # Clear entire packing for trip
    path("<int:trip_id>/clear/", ClearPackingView.as_view(), name='clear_packing'),

    # Packing summary
    path("<int:trip_id>/summary/", PackingSummaryView.as_view(), name='packing_summary'),
]