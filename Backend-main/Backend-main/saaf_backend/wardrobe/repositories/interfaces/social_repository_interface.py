from abc import ABC, abstractmethod

class ISocialRepository(ABC):

    @abstractmethod
    def follow_user(self, follower_id, following_id):
        pass

    @abstractmethod
    def unfollow_user(self, follower_id, following_id):
        pass

    @abstractmethod
    def send_friend_request(self, data):
        pass

    @abstractmethod
    def update_request_status(self, request_id, status):
        pass

    @abstractmethod
    def get_pending_requests(self, user_id):
        pass

    @abstractmethod
    def save_style_match(self, data):
        pass

    @abstractmethod
    def get_user_matches(self, user_id):
        pass

