from django.urls import path
from wardrobe.api.views.frontend_views import (
    WardrobeView,
    DetectClothView,
    ToggleFavoriteView,
    ToggleBasketView,
    GetFavoritesView,
)
from wardrobe.api.views.cloth_views import DeleteClothView

urlpatterns = [
    path('', WardrobeView.as_view(), name='frontend-wardrobe'),
    path('detect/', DetectClothView.as_view(), name='frontend-detect'),
    path('<str:cloth_id>/delete/', DeleteClothView.as_view(), name='frontend-delete-cloth'),
    path('<str:cloth_id>/favorite/', ToggleFavoriteView.as_view(), name='frontend-toggle-favorite'),
    path('<str:cloth_id>/basket/', ToggleBasketView.as_view(), name='frontend-toggle-basket'),
    path('favorites/', GetFavoritesView.as_view(), name='frontend-get-favorites'),
]
