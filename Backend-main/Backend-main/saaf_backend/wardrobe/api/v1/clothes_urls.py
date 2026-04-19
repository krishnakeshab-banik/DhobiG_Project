from django.urls import path
from wardrobe.api.views.cloth_views import *

urlpatterns = [
    path("register/", ClothRegistrationView.as_view(), name="register-cloth"),
    path("<str:cloth_id>/", ClothDetailView.as_view(), name="get-cloth-details"),
    path("<str:cloth_id>/edit/", UpdateClothView.as_view(), name="update-clothes-details"),
    path("<str:cloth_id>/delete/", DeleteClothView.as_view(), name="delete-cloth"),
    path("user/<str:user_id>/", UserClothesView.as_view(), name="get-user-clothes"),
    path("user/<str:user_id>/manage/", ManageClothesView.as_view(), name="manage-clothes"),
]