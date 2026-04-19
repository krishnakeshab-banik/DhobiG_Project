from django.urls import path
from wardrobe.api.views.chatbot_views import ChatbotView

urlpatterns = [
    path("", ChatbotView.as_view(), name="chatbot-message"),
]