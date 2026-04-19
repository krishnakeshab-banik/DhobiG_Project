from django.urls import path
from wardrobe.api.views.recommendation_views import *

urlpatterns = [
    path("generate/", GenerateRecommendationView.as_view(), name="generate_recommendation"),
    path("", GetRecommendationsView.as_view(), name="get_recommendations"),
]