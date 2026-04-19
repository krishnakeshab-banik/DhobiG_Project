from abc import ABC, abstractmethod

class BaseValidator(ABC):
    def __init__(self):
        self.next = None

    def set_next(self, next_validator):
        self.next = next_validator
        return next_validator
    
    def run_next(self, data):
        if self.next:
            return self.next.validate(data)
        return data
    
    @abstractmethod
    def validate(self, data):
        pass
    