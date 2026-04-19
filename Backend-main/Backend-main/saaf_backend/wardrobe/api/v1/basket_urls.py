from django.urls import path
from wardrobe.api.views.basket_views import *

urlpatterns = [
    path("add-cloth/", AddClothToBasketView.as_view(), name="add-cloth-to-basket"),
    path("baskets/", RoomBasketView.as_view(), name="view-all-baskets"),
    path("create/", CreateBasketView.as_view(), name="create-basket"),
]