from rest_framework.views import APIView
from rest_framework.response import Response
from wardrobe.services.weather_service import WeatherForecastService
from wardrobe.services.enhanced.weather_enhanced import SuperWeatherForecastService

class GetTripWeatherView(APIView):
    def get(self, request):
        trip_id = request.GET.get("trip_id")
        destination = request.GET.get("destination")
        dates = request.GET.get("dates")
        
        if not trip_id or not destination or not dates:
            return Response({
                "success": False,
                "error": "trip_id, destination, dates required"
            },
            status=400
            )

        date_list = dates.split(",")
        data = SuperWeatherForecastService.generate_trip_forecast(
            trip_id,
            destination,
            date_list
        )
        return Response({
            "success": True,
            "data": data
        })
    
class BulkCreateForecastView(APIView):
    def post(self, request):
        data = request.data.get("forecast")
        if not data:
            return Response({
                "success": False,
                "error": "Forecast data required"
            }, status=400)
        
        try:
            created = SuperWeatherForecastService.bulk_create_forecast(data_list=data)
            return Response({
                "success": True,
                "data": {
                    "created_count": len(created)
                }
            }, status=201)
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=400)
        
class GetStoredForecastView(APIView):
    def get(self, request):
        trip_id = request.GET.get("trip_id")
        if not trip_id:
            return Response({
                "success": False,
                "error": "trip_id required"
            }, status=400)
        
        data = SuperWeatherForecastService.get_trip_forecast(trip_id)
        return Response({
            "success": True,
            "data": data
        }, status=200)
    
class GetForecastByDateView(APIView):
    def get(self, request):
        trip_id = request.GET.get("trip_id")
        date = request.GET.get("date")
        if not trip_id or not date:
            return Response({
                "success": False,
                "error": "trip_id and date required"
            }, status=400)
        
        forecast = SuperWeatherForecastService.get_forecast_by_date(trip_id, date)

        if not forecast:
            return Response({
                "success": False,
                "error": "forecast not found"
            }, status=400)
        
        return Response({
            "success": True,
            "data": {
                "date": forecast.date,
                "temperature": forecast.temperature,
                "condition": forecast.condition
            }
        },status=200)
    
class UpdateForecastView(APIView):
    def patch(self, request):
        trip_id = request.GET.get("trip_id")
        date = request.GET.get("date")
        update_data = request.GET.get("update_data")
        if not trip_id or not date or not update_data:
            return Response({
                "success": False,
                "error": "trip_id , date, and update_data required"
            }, status=400)
        
        updated = SuperWeatherForecastService.update_forecast(trip_id, date, update_data)
        return Response({
            "success": True,
            "data": {
                "date": updated.date,
                "temperature": updated.temperature,
                "condition": updated.condition
            }
        }, status=200)
    
class DeleteTripForecastView(APIView):
    def delete(self, request):
        trip_id = request.GET.get("trip_id")
        if not trip_id:
            raise Response({
                "success": False,
                "error": "trip_id is required"
            }, status=400)
        
        deleted = SuperWeatherForecastService.delete_trip_forecast(trip_id)
        return Response({
            "success": True,
            "message": f"{deleted[0]} records deleted"
        }, status=200)