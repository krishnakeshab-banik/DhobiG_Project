from wardrobe.observers.subject import Subject
from wardrobe.observers.observer import Observer


class EventManager(Subject):

    def __init__(self):
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer):
        self.observers.append(observer)

    def unsubscribe(self, observer: Observer):
        self.observers.remove(observer)

    def notify(self, event):

        for observer in self.observers:
            observer.update(event)