from abc import ABC, abstractmethod

class IFeedRepository(ABC):

    @abstractmethod
    def create_post(self, data):
        pass

    @abstractmethod
    def get_feed(self, user_ids, page=1, limit=10):
        pass

    @abstractmethod
    def get_post(self, post_id):
        pass

    @abstractmethod
    def attach_outfit(self, data):
        pass

    @abstractmethod
    def like_post(self, user_id, post_id):
        pass

    @abstractmethod
    def unlike_post(self, user_id, post_id):
        pass

    @abstractmethod
    def add_comment(self, data):
        pass

    @abstractmethod
    def delete_comment(self, comment_id, user_id):
        pass