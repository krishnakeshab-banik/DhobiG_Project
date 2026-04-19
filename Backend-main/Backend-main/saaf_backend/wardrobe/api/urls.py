from django.urls import path, include
from wardrobe.api.v1 import user_urls
urlpatterns = [
    path("barcode/", include("wardrobe.api.v1.barcode_urls")),
    path("clothes/", include("wardrobe.api.v1.clothes_urls")),
    path("basket/", include("wardrobe.api.v1.basket_urls")),
    path("users/", include(user_urls)),
    path("orders/", include("wardrobe.api.v1.order_urls")),
    path("favorites/", include("wardrobe.api.v1.favorites_urls")),
    path("collections/", include("wardrobe.api.v1.collections_urls")),
    path("trips/", include("wardrobe.api.v1.trip_urls")),
    path("itinerary/", include("wardrobe.api.v1.itinerary_urls")),
    path("outfits/", include("wardrobe.api.v1.outfit_urls")),
    path("suitcase/", include("wardrobe.api.v1.suitcase_urls")),
    path("packing/", include("wardrobe.api.v1.packing_urls")),
    path("wardrobe/", include("wardrobe.api.v1.frontend_urls")),
    path("chatbot/", include("wardrobe.api.v1.chatbot_urls")),

    # -------------------------
    # ADD THESE (NEW MODULES)
    # -------------------------
    path("social/", include("wardrobe.api.v1.social_urls")),
    path("recommendations/", include("wardrobe.api.v1.recommendation_urls")),
    path("feed/", include("wardrobe.api.v1.feed_urls")),
    path("feedback/", include("wardrobe.api.v1.feedback_urls")),
    path("calendar/", include("wardrobe.api.v1.calendar_urls")),
]