from wardrobe.observers.event_manager import EventManager
from wardrobe.observers.mongo_logger import MongoLogger
from wardrobe.observers.analytics_logger import AnalyticsLogger

event_manager = EventManager()

event_manager.subscribe(MongoLogger())
event_manager.subscribe(AnalyticsLogger())