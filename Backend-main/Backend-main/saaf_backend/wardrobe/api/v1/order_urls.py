from django.urls import path
from wardrobe.api.views.order_views import *

urlpatterns = [
    path("create/", CreateOrderView.as_view(), name="create-order"),
    path("history/", OrderHistoryView.as_view(), name="view-order-history"),
]