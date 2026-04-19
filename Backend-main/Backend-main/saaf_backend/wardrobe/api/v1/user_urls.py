from django.http import HttpResponse
from django.urls import path
from wardrobe.api.views.profile_views import *
from wardrobe.api.views.basket_views import *
from wardrobe.api.views.profile_views import *

urlpatterns = [
    path("", lambda request: HttpResponse("API ROOT WORKING")),
    path("test/", lambda request: HttpResponse("USER URL WORKING")),
    path("create/", CreateUserView.as_view(), name="create-user"),
    path("roommates/", RoommatesView.as_view()),  # ✅ put BEFORE dynamic
    path("<uuid:user_id>/profile/", ProfileView.as_view()),
]