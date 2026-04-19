from rest_framework.views import APIView
from rest_framework.response import Response
from wardrobe.services.social_service import SocialService
from wardrobe.services.enhanced.social_enhanced import SuperSocialService

class FollowUserView(APIView):
    def post(self, request, user_id):
        follower_id = request.data.get("follower_id")
        if follower_id == "demo" or str(user_id) == "demo":
            return Response({"success": True, "message": "Demo follow ignored"})
        SuperSocialService.follow_user(follower_id, user_id)
        return Response({"success": True})
    
class UnfollowUserView(APIView):
    def delete(self, request, user_id):
        follower_id = request.data.get("follower_id")
        if follower_id == "demo" or str(user_id) == "demo":
            return Response({"success": True, "message": "Demo unfollow ignored"})
        SuperSocialService.unfollow_user(follower_id, user_id)
        return Response({
            "success": True,
            "message": "Unfollowed successfully"
        })
    
class SendFriendRequestView(APIView):
    def post(self, request):
        sender_id = request.data.get("sender_id")
        receiver_id = request.data.get("receiver_id")
        if sender_id == "demo" or receiver_id == "demo":
            return Response({"success": True, "message": "Demo friend request ignored"})
        SuperSocialService.send_friend_request(sender_id, receiver_id)
        return Response({
            "success": True
        })
    
class GetPendingRequestView(APIView):
    def get(self, request):
        user_id = request.GET.get("user_id")
        if user_id == "demo":
            return Response({"success": True, "data": []})
        data = SuperSocialService.get_pending_requests(user_id)
        return Response({
            "success": True,
            "data": data
        })
    
