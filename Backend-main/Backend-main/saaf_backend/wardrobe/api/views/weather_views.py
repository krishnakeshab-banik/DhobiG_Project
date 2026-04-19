from rest_framework.views import APIView
from rest_framework.response import Response
from wardrobe.services.weather_cache_service import WeatherCacheService
from wardrobe.services.enhanced.weather_cache_enhanced import SuperWeatherCacheService

class GetWeatherView(APIView):
    def get(self, request):
        location = request.GET.get("location")
        date = request.GET.get("date")
        if not location or not date:
            return Response({
                "success": False,
                "error": "location & date required"
            },
            status=400
            )
        data = SuperWeatherCacheService.get_weather(location, date)
        return Response({
            "success": True,
            "data": data
        })