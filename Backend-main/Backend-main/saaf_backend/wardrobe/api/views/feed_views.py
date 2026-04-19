from rest_framework.views import APIView
from rest_framework.response import Response
from wardrobe.services.feed_service import FeedService
from wardrobe.services.enhanced.feed_enhanced import SuperFeedService
class CreatePostView(APIView):
    def post(self, request):
        try:
            post_id = SuperFeedService.create_post(
                user_id=request.data.get("user_id"),
                image = request.data.get("image"),
                description=request.data.get("description"),
                outfit_id=request.data.get("outfit_id")
            )
            return Response({
                "success": True,
                "data": {
                    "post_id" : post_id
                }
            })
        except Exception as e:
            return Response({
                "success" : False,
                "error": str(e)
            },
            status=400
            )
        
class GetPostView(APIView):
    def get(self, request, post_id):
        post = SuperFeedService.get_post(post_id)
        if not post:
            return Response({
                "success": False,
                "error": "Post not found"
            }, status=404)
        return Response({
            "success": True,
            "data": {
                "id": post.id,
                "image": post.image,
                "description": post.description,
                "created_at": post.created_at
            }
        })

class GetFeedView(APIView):
    def get(self, request):
        user_id = request.GET.get("user_id")
        page = int(request.GET.get("page", 1))
        limit = int(request.GET.get("limit", 10))
        data = SuperFeedService.get_feed(user_id, page, limit)
        return Response({
            "success": True,
            "data": data
        })
    
class LikePostView(APIView):
    def post(self, request, post_id):
        SuperFeedService.like_post(request.data.get("user_id"), post_id)
        return Response({
            "success": True
        })
    
class UnlikePostView(APIView):
    def delete(self, request, post_id):
        user_id = request.data.get("user_id")
        if not user_id:
            return Response({
                "success": False,
                "error": "user_id required"
            }, status=400)
        SuperFeedService.unlike_post(user_id, post_id)
        return Response({
            "success": True,
            "message": "Post unliked"
        })
    
class CommentPostView(APIView):
    def post(self, request, post_id):
        SuperFeedService.comment_post(
            request.data.get("user_id"),
            post_id,
            request.data.get("text")
        )
        return Response({
                "success": True
            })
    
class DeleteCommentView(APIView):
    def delete(self, request, comment_id):
        user_id = request.data.get("user_id")
        SuperFeedService.delete_comment(comment_id, user_id)
        return Response({
            "success": True,
            "message": "Comment deleted"
        })
