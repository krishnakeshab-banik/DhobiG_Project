from django.urls import path
from wardrobe.api.views.suitcase_views import *

urlpatterns = [

    # -------------------------
    # Suitcase (Trip Level)
    # -------------------------
    path("trip/<int:trip_id>/", GetSuitcaseView.as_view(), name='get_suitcase'),
    path("trip/<int:trip_id>/clear/", ClearSuitcaseView.as_view(), name='clear_suitcase'),

    # -------------------------
    # Suitcase Items
    # -------------------------
    path("items/", AddSuitcaseItemView.as_view(), name='add_suitcase_item'),
    path("items/bulk-update/", BulkUpdateSuitcaseView.as_view(), name='bulk_update_suitcase'),

    path("items/<int:item_id>/", GetSuitcaseItemView.as_view(), name='get_suitcase_item'),
    path("items/<int:item_id>/update/", UpdateSuitcaseItemView.as_view(), name='update_suitcase_item'),
    path("items/<int:item_id>/delete/", RemoveSuitcaseItemView.as_view(), name='remove_suitcase_item'),
]