from wardrobe.models.cloth_model import Cloth
from wardrobe.repositories.interfaces.cloth_repository_interface import IClothRepository

class PostgresClothRepository(IClothRepository):

    def find_by_barcode(self, barcode_id):
        return Cloth.objects.filter(barcode_id=barcode_id).first()

    def create_cloth(self, cloth_data):
        return Cloth.objects.create(**cloth_data)

    def find_by_id(self, cloth_id):
        return Cloth.objects.filter(id=cloth_id).first()

    def find_by_sso_id(self, sso_id):
        return list(Cloth.objects.filter(sso_id=sso_id))

    def delete_cloth(self, cloth_id):
        return Cloth.objects.filter(id=cloth_id).delete()

    def update_cloth(self, cloth_id, update_data):
        Cloth.objects.filter(id=cloth_id).update(**update_data)
        return self.find_by_id(cloth_id)

    def update_status(self, cloth_id, status):
        Cloth.objects.filter(id=cloth_id).update(status=status)