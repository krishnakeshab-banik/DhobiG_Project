from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# from django.contrib import admin
# from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # ✅ THIS LINE MUST EXIST
    path("api/v1/", include("wardrobe.api.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    