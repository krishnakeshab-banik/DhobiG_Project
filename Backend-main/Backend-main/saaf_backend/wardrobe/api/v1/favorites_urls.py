from django.urls import path
from wardrobe.api.views.favorite_views import *

urlpatterns = [
    path("", GetFavoritesView.as_view()),
    path("add/", AddFavoriteView.as_view()),
    path("<int:favorite_id>/", RemoveFavoriteView.as_view()),
]