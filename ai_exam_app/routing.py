from django.urls import re_path

from .consumers import ExamMonitorConsumer


websocket_urlpatterns = [
    re_path(r"^ws/monitor/(?P<exam_id>\d+)/$", ExamMonitorConsumer.as_asgi()),
]
