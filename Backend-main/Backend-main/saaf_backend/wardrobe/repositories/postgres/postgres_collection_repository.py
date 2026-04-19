from wardrobe.models.collection_model import Collection, CollectionItem
from wardrobe.repositories.interfaces.collection_repository_interface import ICollectionRepository

class PostgresCollectionRepository(ICollectionRepository):

    def create_collection(self, user_id, name):
        return Collection.objects.create(user_id=user_id, name=name)

    def collection_exists(self, user_id, name):
        return Collection.objects.filter(user_id=user_id, name=name).exists()

    def add_item(self, collection, cloth_id):
        return CollectionItem.objects.create(
            collection=collection,
            cloth_id=cloth_id
        )

    def get_user_collections(self, user_id):
        return Collection.objects.filter(user_id=user_id)

    def get_collection_items(self, collection):
        return CollectionItem.objects.filter(
            collection=collection
        ).select_related('cloth')