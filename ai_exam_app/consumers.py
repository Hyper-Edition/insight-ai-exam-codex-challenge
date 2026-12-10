from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncJsonWebsocketConsumer

from .models import Exam


class ExamMonitorConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        session = self.scope.get("session")
        username = session.get("username") if session else None
        role = session.get("role") if session else None
        exam_id = self.scope["url_route"]["kwargs"]["exam_id"]

        if role != "teacher" or not username or not await self.teacher_owns_exam(username, exam_id):
            await self.close(code=4403)
            return

        self.group_name = f"monitor_exam_{exam_id}"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "group_name"):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def send_cheating_event(self, event):
        await self.send_json({
            "student": event.get("student", "Student"),
            "violation_type": event.get("violation_type", "unknown"),
            "confidence": event.get("confidence", 0),
            "timestamp": event.get("timestamp", ""),
        })

    @database_sync_to_async
    def teacher_owns_exam(self, username, exam_id):
        return Exam.objects.filter(id=exam_id, teacher__username=username).exists()
