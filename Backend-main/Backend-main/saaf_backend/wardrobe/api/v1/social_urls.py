from django.urls import path
from wardrobe.api.views.social_views import *

urlpatterns = [

    # -------------------------
    # Follow System
    # -------------------------
    path("follow/<int:user_id>/", FollowUserView.as_view(), name="follow_user"),
    path("unfollow/<int:user_id>/", UnfollowUserView.as_view(), name="unfollow_user"),

    # -------------------------
    # Friend Requests
    # -------------------------
    path("friend-request/", SendFriendRequestView.as_view(), name="send_friend_request"),
    path("friend-request/pending/", GetPendingRequestView.as_view(), name="get_pending_requests"),
]