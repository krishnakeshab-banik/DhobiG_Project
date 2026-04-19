from django.core.management.base import BaseCommand
from wardrobe.config.mongo import *

class Command(BaseCommand):
    help = "Create MongoDB indexes"

    def handle(self, *args, **kwargs):
        self.stdout.write("Creating MongoDB indexes...")

        trip_collection.create_index("user_id")
        trip_collection.create_index("timestamp")

        outfit_collection.create_index("user_id")
        packing_collection.create_index("user_id")

        social_collection.create_index("user_id")
        logs_collection.create_index("timestamp")

        self.stdout.write(self.style.SUCCESS("Indexes created successfully!"))