from wardrobe.observers.observer import Observer
from wardrobe.config.mongo import logs_collection

class MongoLogger(Observer):

    def update(self, event):
        try:
            logs_collection.insert_one(event)
        except Exception as e:
            print("Mongo logging failed:", e)