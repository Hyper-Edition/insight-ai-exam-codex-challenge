from django.db import models
from django.db.models import Sum
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password
import uuid


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50, unique=True)
    roll_number = models.CharField(max_length=50, unique=True)

    SEMESTER_CHOICES = [
        ('1', '1st Semester'), ('2', '2nd Semester'), ('3', '3rd Semester'),
        ('4', '4th Semester'), ('5', '5th Semester'), ('6', '6th Semester'),
        ('7', '7th Semester'), ('8', '8th Semester'),
    ]
    semester = models.CharField(max_length=2, choices=SEMESTER_CHOICES)

    GENDER_CHOICES = [('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    department = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)

    profile_image = models.ImageField(upload_to='student_profiles/', null=True, blank=True)
    face_image = models.ImageField(upload_to='student_faces/', null=True, blank=True)

    is_blocked = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)


    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.full_name or self.username


class Teacher(models.Model):
    full_name = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=50, unique=True)
    age = models.IntegerField()
    address = models.TextField()
    department = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    profile_image = models.ImageField(
    upload_to='teacher_profiles/',
    null=True,
    blank=True
)

    is_verified = models.BooleanField(default=False)
    is_blocked = models.BooleanField(default=False)
    trial_exam_creations = models.PositiveIntegerField(default=0)
    paid_exam_credits = models.PositiveIntegerField(default=0)
    subscription_expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.full_name or self.username


class BillingPayment(models.Model):
    PURPOSE_CHOICES = [
        ("exam_credit", "Single exam credit"),
        ("monthly_pass", "30-day teacher pass"),
    ]
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("paid", "Paid"),
    ]

    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="payments")
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES)
    amount_paise = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    razorpay_order_id = models.CharField(max_length=80, unique=True)
    razorpay_payment_id = models.CharField(max_length=80, unique=True, null=True, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.teacher.username} · {self.get_purpose_display()} · {self.status}"


class Exam(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    exam_code = models.CharField(max_length=10, unique=True, blank=True)
    start_time = models.DateTimeField()
    duration = models.IntegerField(default=60)
    total_marks = models.IntegerField(default=100)
    target_department = models.CharField(max_length=100, blank=True, help_text="Optional department/class cohort allowed to take this exam")
    target_semester = models.CharField(max_length=2, blank=True, choices=[('', 'All semesters')] + Student.SEMESTER_CHOICES)

    ai_enabled = models.BooleanField(default=True)
    face_detection = models.BooleanField(default=True)
    object_detection = models.BooleanField(default=False)
    gaze_tracking = models.BooleanField(default=False)
    question_wise_timer = models.BooleanField(default=False)
    time_per_question = models.IntegerField(default=60)

    is_published = models.BooleanField(default=False)
    is_disabled = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    # Cheating policy
    cheating_threshold = models.IntegerField(default=3, help_text="Maximum allowed cheating incidents per student")
    cheating_window = models.IntegerField(default=5, help_text="Time window (in minutes) to count incidents")
    auto_terminate = models.BooleanField(default=True, help_text="Automatically terminate student exam if threshold exceeded")
    auto_unpublish_at = models.DateTimeField(null=True, blank=True, help_text="Optional: automatically unpublish exam at this date/time")

    def save(self, *args, **kwargs):
        if not self.exam_code:
            self.exam_code = uuid.uuid4().hex[:8].upper()
        super().save(*args, **kwargs)

    def update_total_marks(self):
        total = self.questions.aggregate(total=Sum('marks'))['total']
        self.total_marks = total if total is not None else 0
        self.save(update_fields=['total_marks'])

    @property
    def end_time(self):
        return self.start_time + timezone.timedelta(minutes=self.duration)

    def is_active(self):
        now = timezone.now()
        return self.start_time <= now <= self.end_time and self.is_published and not self.is_disabled

    def __str__(self):
        return f"{self.title} ({self.exam_code})"


class Question(models.Model):
    QUESTION_TYPES = [
        ('mcq', 'Multiple Choice'),
        ('descriptive', 'Descriptive'),
        ('true_false', 'True/False'),
        ('short', 'Short Answer'),
    ]
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name="questions")
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES)
    text = models.TextField()
    option_a = models.CharField(max_length=255, blank=True, null=True)
    option_b = models.CharField(max_length=255, blank=True, null=True)
    option_c = models.CharField(max_length=255, blank=True, null=True)
    option_d = models.CharField(max_length=255, blank=True, null=True)
    correct_option = models.TextField(blank=True, null=True)
    marks = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.exam.title} - {self.text[:30]}"


class ExamAttempt(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    started_at = models.DateTimeField(default=timezone.now)
    completed = models.BooleanField(default=False)
    total_score = models.FloatField(default=0)

    class Meta:
        unique_together = ('student', 'exam')

    def __str__(self):
        return f"{self.student} - {self.exam}"


class Answer(models.Model):
    attempt = models.ForeignKey(ExamAttempt, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer_text = models.TextField(blank=True, null=True)
    ai_score = models.FloatField(blank=True, null=True)
    ai_confidence = models.FloatField(blank=True, null=True)
    teacher_score = models.FloatField(blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["attempt", "question"], name="unique_answer_per_attempt_question")]

    def __str__(self):
        return f"{self.attempt.student} - {self.question.id}"


class CheatingLog(models.Model):
    VIOLATION_TYPES = [
        ('multiple_faces', 'Multiple Faces'),
        ('no_face', 'Face Not Detected'),
        ('mobile_phone', 'Mobile Phone Detected'),
        ('book_detected', 'Book Detected'),
        ('laptop_detected', 'Laptop Detected'),
        ('gaze_deviation', 'Gaze Deviation'),
        ('tab_switch', 'Tab Switching'),
        ('fullscreen_exit', 'Fullscreen Exit'),
        ('copy_attempt', 'Copy Attempt'),
        ('paste_attempt', 'Paste Attempt'),
        ('cut_attempt', 'Cut Attempt'),
        ('right_click', 'Right Click'),
        ('keyboard_shortcut', 'Keyboard Shortcut'),
        ('audio_detected', 'Suspicious Audio'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    violation_type = models.CharField(max_length=50, choices=VIOLATION_TYPES)
    confidence = models.FloatField(default=0)
    screenshot = models.ImageField(upload_to='cheating_evidence/', null=True, blank=True)
    timestamp = models.DateTimeField(default=timezone.now)
    description = models.TextField(blank=True, null=True)
    weight = models.FloatField(default=1)

    def __str__(self):
        return f"{self.student} - {self.violation_type}"


class ActivityLog(models.Model):
    user_type = models.CharField(max_length=20, blank=True, null=True)
    username = models.CharField(max_length=100, blank=True, null=True)
    action = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.username} - {self.action}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=50, blank=True, null=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    newsletter = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    replied = models.BooleanField(default=False)
    replied_at = models.DateTimeField(blank=True, null=True)
    reply_message = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class PasswordResetRequest(models.Model):
    ACCOUNT_TYPES = [('student', 'Student'), ('teacher', 'Teacher')]
    email = models.EmailField()
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPES)
    token_hash = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(default=timezone.now)
    used_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.account_type} password reset for {self.email}"
