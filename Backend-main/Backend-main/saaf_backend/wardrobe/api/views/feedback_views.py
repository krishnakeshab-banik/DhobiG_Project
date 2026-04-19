from rest_framework.views import APIView
from rest_framework.response import Response
from wardrobe.services.feedback_service import FeedbackService
from wardrobe.services.enhanced.feedback_enhanced import SuperFeedbackService
class RequestFeedbackView(APIView):
    def post(self, request):
        SuperFeedbackService.request_feedback(
            request.data.get("user_id"),
            request.data.get("outfit_id"),
            request.data.get("notes")
        )
        return Response({"success": True})
    
class GetFeedbackView(APIView):
    def get(self, request):
        data = SuperFeedbackService.get_recent_feedback(request.GET.get("user_id"))
        return Response({"success": True, "data": data})
    
    