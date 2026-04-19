from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.recommendation_service import RecommendationService
from wardrobe.services.enhanced.recommendation_enhanced import SuperRecommendationService

class GenerateRecommendationView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")
        base_outfit_id = request.data.get("base_outfit_id")
        input_metadata = request.data.get("metadata")
        if not user_id or not input_metadata:
            return Response({
                "success": False,
                "error": "user_id and metadata are required"
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            recommendation = SuperRecommendationService.generate_recommendation(
                user_id,
                base_outfit_id,
                input_metadata
            )

            return Response({
                "success": True,
                "data" : {
                    "recommendation_id": recommendation.id,
                    "recommended_items": recommendation.recommended_items,
                    "confidence_score": recommendation.confidence_score
                }
            }, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        

class GetRecommendationsView(APIView):
    def get(self, request):
        user_id = request.GET.get("user_id")
        if not user_id:
            return Response({
                "success": False,
                "error": "user_id id required"
            }, status=status.HTTP_400_BAD_REQUEST)
        
        data = SuperRecommendationService.get_recommendations(user_id)

        return Response({
            "success": True,
            "data": [
                {
                    "id": r.id,
                    "recommended_items": r.recommended_items,
                    "confidence_score": r.confidence_score,
                    "created_at": r.created_at
                }
                for r in data
            ]
        }, status=status.HTTP_200_OK)
    
