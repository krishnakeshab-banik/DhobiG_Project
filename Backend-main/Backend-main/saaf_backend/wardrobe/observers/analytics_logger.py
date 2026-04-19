from wardrobe.observers.observer import Observer
from wardrobe.config.mongo import (
    trip_collection,
    outfit_collection,
    packing_collection,
    social_collection,
    user_collection,
    system_collection
)
from datetime import datetime


class AnalyticsLogger(Observer):

    def update(self, event):
        try:
            event_type = event.get("event_type", "UNKNOWN")
            user_id = event.get("user_id")
            data = event.get("data", {})

            doc = {
                "user_id": str(user_id) if user_id else None,
                "event_type": event_type,
                "metadata": data,
                "timestamp": event.get("timestamp", datetime.utcnow())
            }

            # ---------------- ROUTING ----------------

            # 🧳 Trip + Itinerary + Calendar
            if event_type.startswith("TRIP") or event_type.startswith("ITINERARY") or event_type.startswith("CALENDAR"):
                trip_collection.insert_one(doc)

            # 👕 Outfit + Recommendation
            elif event_type.startswith("OUTFIT") or event_type.startswith("RECOMMENDATION"):
                outfit_collection.insert_one(doc)

            # 🎒 Packing + Suitcase
            elif event_type.startswith("PACKING") or event_type.startswith("SUITCASE"):
                packing_collection.insert_one(doc)

            # 📱 Social + Feed + Favorites + Collections
            elif event_type.startswith("SOCIAL") or event_type in [
                "POST_CREATED", "LIKE_ADDED", "LIKE_REMOVED",
                "COMMENT_ADDED", "COMMENT_DELETED",
                "FOLLOW_USER", "UNFOLLOW_USER",
                "FAVORITE_ADDED", "FAVORITE_REMOVED",
                "COLLECTION_CREATED"
            ]:
                social_collection.insert_one(doc)

            # 👤 User events
            elif event_type.startswith("USER"):
                user_collection.insert_one(doc)

            # 🌦 System / Infra (Weather, Cache, AI infra etc.)
            else:
                system_collection.insert_one(doc)

        except Exception as e:
            print("Analytics logging failed:", e)