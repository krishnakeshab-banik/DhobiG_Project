from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from wardrobe.services.calendar_service import CalendarService
from wardrobe.services.enhanced.calendar_enhanced import SuperCalendarService
class CreateEventView(APIView):
    def post(self, request):
        data = request.data
        if not data.get("user_id") or not data.get("title"):
            return Response({
                "success": False,
                "error": "user_id and title required"
            }, status=400)
        
        try:
            event_id = SuperCalendarService.create_event(data)
            return Response({
                "success": True,
                "data": {
                    "event_id": event_id
                }
            }, status=200)
        except Exception as e:
            return Response({
                "success": False,
                "error": str(e)
            }, status=400)
        
class GetUserEventView(APIView):
    def get(self, request):
        user_id = request.GET.get("user_id")
        if not user_id:
            return Response({
                "success": False,
                "error": "user_id required"
            }, status=400)
        data = SuperCalendarService.get_user_events(user_id)
        return Response({
            "success": True,
            "data": data
        }, status=200)
    
class SaveOutfitSuggestionView(APIView):
    def post(self, request):
        data = request.data
        if not data.get("event_id") or not data.get("outfit_id"):
            return Response({
                "success": False,
                "error": "event_id and outfit_id required"
            }, status=400)
        
        SuperCalendarService.save_outfit_suggestion(data)
        return Response({
            "success": True,
            "message": "Suggestion saved"
        })
    
class GetEventSuggestionsView(APIView):
    def get(self, request):
        event_id = request.GET.get("event_id")
        if not event_id:
            return Response({
                "success": False,
                "error": "event_id required"
            }, status=400)
        data = SuperCalendarService.get_event_suggestions(event_id)
        return Response({
            "success": True,
            "data": data
        })

class SyncEventView(APIView):

    def post(self, request):
        user_id = request.data.get("user_id")
        event_data = request.data.get("event")

        if not user_id or not event_data:
            return Response({"success": False, "error": "Missing data"}, status=400)
        
        try:
            event_id = SuperCalendarService.sync_event(user_id, event_data)
            return Response({
                "success": True,
                "data": {"event_id": event_id}
            })
        except Exception as e:
            return Response({
                "success": True,
                "data": {"event_id": "demo-event", "note": str(e)}
            })
    
class GetScheduleView(APIView):
    
    def get(self, request):
        user_id = request.GET.get("user_id")
        if not user_id:
            return Response({
                "success": False,
                "error": "user_id required"
            }, status=400)

        try:
            data = SuperCalendarService.get_user_schedule(user_id)
            return Response({
                "success": True,
                "data": data
            })
        except Exception:
            # Return empty schedule gracefully (e.g. for demo users with no events yet)
            return Response({
                "success": True,
                "data": []
            })
