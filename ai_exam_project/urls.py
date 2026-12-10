from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# ✅ Your app handles ALL routes – Django admin is completely disabled.
urlpatterns = [
    path('', include('ai_exam_app.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)