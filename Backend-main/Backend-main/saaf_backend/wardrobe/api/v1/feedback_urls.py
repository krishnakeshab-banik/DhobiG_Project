from django.urls import path
from wardrobe.api.views.feedback_views import *

urlpatterns = [

    # Request feedback
    path("request/", RequestFeedbackView.as_view(), name="request_feedback"),

    # Get feedback
    path("", GetFeedbackView.as_view(), name="get_feedback"),
]