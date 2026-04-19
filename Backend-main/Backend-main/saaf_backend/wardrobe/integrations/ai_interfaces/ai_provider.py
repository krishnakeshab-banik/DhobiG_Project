from abc import ABC, abstractmethod

class AIProvider(ABC):
    @abstractmethod
    def extract_metadata(self, image):
        pass

    @abstractmethod
    def generate_description(self, metadata):
        pass

    