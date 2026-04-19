from wardrobe.config.mongo import *

def run():
    print("Creating MongoDB indexes...")

    trip_collection.create_index("user_id")
    trip_collection.create_index("timestamp")

    outfit_collection.create_index("user_id")
    packing_collection.create_index("user_id")

    social_collection.create_index("user_id")
    logs_collection.create_index("timestamp")

    print("Indexes created successfully!")

run()