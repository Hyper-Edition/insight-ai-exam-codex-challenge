from . import models
from django.utils import timezone

# Weight per violation
VIOLATION_WEIGHTS = {
    "multiple_faces": 4,      # increased severity
    "no_face": 1,
    "mobile_phone": 5,        # most severe
    "book_detected": 3,
    "laptop_detected": 3,
    "gaze_deviation": 2,
    "tab_switch": 3,
    "fullscreen_exit": 3,
    "audio_detected": 2,
}

def calculate_cheating_probability(student, exam):
    """
    Calculate cheating probability (0–100) with time decay.
    Recent violations contribute more.
    """
    logs = models.CheatingLog.objects.filter(
        student=student,
        exam=exam
    ).order_by("-timestamp")

    total_score = 0.0
    now = timezone.now()
    exam_start = exam.start_time
    exam_end = exam.start_time + timezone.timedelta(minutes=exam.duration)
    total_duration = (exam_end - exam_start).total_seconds()

    for log in logs:
        weight = VIOLATION_WEIGHTS.get(log.violation_type, 1)
        # Time decay: violations in last 10% of exam count more
        if total_duration > 0:
            time_ratio = (now - log.timestamp).total_seconds() / total_duration
            decay = max(0.5, 1 - time_ratio * 0.5)   # older -> less weight
        else:
            decay = 1.0
        total_score += weight * (log.confidence / 100.0) * decay

    # Scale to percentage (each weighted violation contributes up to 10%)
    probability = min(total_score * 10, 100.0)
    return round(probability, 2)