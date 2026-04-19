##-------------------- Code Below Added in Fifth Iteration -----------------

# wardrobe/repositories/postgres/user_repository.py

from wardrobe.models.user_model import User
from wardrobe.repositories.interfaces.user_repository_interface import IUserRepository

class MySqlUserRepository(IUserRepository):

    def create_user(self, user_data):
        return User.objects.create(**user_data)

    def find_by_id(self, user_id):
        return User.objects.filter(id=user_id).first()

    def find_by_phone(self, phone):
        return User.objects.filter(phone=phone).first()

    def find_by_room(self, room_id):
        return User.objects.filter(room_id=room_id)

    def update_user(self, user_id, update_data):
        return User.objects.filter(id=user_id).update(**update_data)