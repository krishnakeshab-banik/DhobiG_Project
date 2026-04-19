from pymongo import MongoClient
from django.conf import settings

import os
client = MongoClient(settings.MONGO_URI)
# db = client["saaf_logs"]
# logs_collection = db["logs"]
db = client["wardrobe_analytics"]

# raw logs
logs_collection = db["events"]

# domain collections
trip_collection = db["trip_events"]
outfit_collection = db["outfit_events"]
packing_collection = db["packing_events"]
social_collection = db["social_events"]
user_collection = db["user_events"]
system_collection = db["system_events"]