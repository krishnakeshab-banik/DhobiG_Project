from django.urls import path
from wardrobe.api.views.feed_views import *

urlpatterns = [

    # Create post
    path("create/", CreatePostView.as_view(), name="create_post"),

    # Get feed
    path("", GetFeedView.as_view(), name="get_feed"),

    # Get single post
    path("<int:post_id>/", GetPostView.as_view(), name="get_post"),

    # Like / Unlike post
    path("<int:post_id>/like/", LikePostView.as_view(), name="like_post"),
    path("<int:post_id>/unlike/", UnlikePostView.as_view(), name="unlike_post"),

    # Comment on post
    path("<int:post_id>/comment/", CommentPostView.as_view(), name="comment_post"),

    # Delete comment
    path("comments/<int:comment_id>/delete/", DeleteCommentView.as_view(), name="delete_comment"),
]