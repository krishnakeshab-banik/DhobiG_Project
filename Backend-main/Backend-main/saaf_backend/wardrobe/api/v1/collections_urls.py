from django.urls import path
from wardrobe.api.views.collections_views import *

urlpatterns = [
    path("", GetCollectionsView.as_view()),
    path("create/", CreateCollectionView.as_view()),
]