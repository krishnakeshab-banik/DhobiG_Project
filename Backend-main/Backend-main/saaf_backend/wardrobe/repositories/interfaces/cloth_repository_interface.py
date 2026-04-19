from abc import ABC, abstractmethod

class IClothRepository(ABC):

    @abstractmethod
    def find_by_barcode(self, barcode_id): pass

    @abstractmethod
    def create_cloth(self, cloth_data): pass

    @abstractmethod
    def find_by_id(self, cloth_id): pass

    @abstractmethod
    def find_by_sso_id(self, sso_id): pass

    @abstractmethod
    def delete_cloth(self, cloth_id): pass

    @abstractmethod
    def update_cloth(self, cloth_id, update_data): pass

    @abstractmethod
    def update_status(self, cloth_id, status): pass