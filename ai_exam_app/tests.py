from datetime import timedelta

from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Exam, Question, Student, Teacher


class ExamModelTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(
            full_name="Avery Teacher",
            email="teacher@example.test",
            username="avery",
            password="unused",
            is_verified=True,
        )

    def make_exam(self, **overrides):
        values = {
            "title": "General knowledge",
            "teacher": self.teacher,
            "start_time": timezone.now(),
            "duration": 30,
        }
        values.update(overrides)
        return Exam.objects.create(**values)

    def test_exam_receives_shareable_code(self):
        exam = self.make_exam()

        self.assertEqual(len(exam.exam_code), 8)
        self.assertTrue(exam.exam_code.isalnum())

    def test_exam_is_active_only_inside_published_window(self):
        exam = self.make_exam(start_time=timezone.now() - timedelta(minutes=1), is_published=True)

        self.assertTrue(exam.is_active())
        exam.is_disabled = True
        exam.save(update_fields=["is_disabled"])
        self.assertFalse(exam.is_active())

    def test_question_marks_can_be_recalculated(self):
        exam = self.make_exam()
        Question.objects.create(exam=exam, question_type="mcq", text="One?", marks=2)
        Question.objects.create(exam=exam, question_type="short", text="Two?", marks=5)

        exam.update_total_marks()
        exam.refresh_from_db()

        self.assertEqual(exam.total_marks, 7)


@override_settings(
    STORAGES={
        "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }
)
class RoleAccessTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(
            full_name="Casey Teacher",
            email="casey@example.test",
            username="casey",
            password="unused",
            is_verified=True,
        )
        self.student = Student.objects.create(
            full_name="Jordan Student",
            email="jordan@example.test",
            username="jordan",
            password="unused",
        )

    def test_public_homepage_is_available_without_sign_in(self):
        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)

    def test_student_dashboard_redirects_to_student_login(self):
        response = self.client.get(reverse("student_dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('student_login')}?next={reverse('student_dashboard')}",
        )

    def test_teacher_dashboard_redirects_to_teacher_login(self):
        response = self.client.get(reverse("teacher_dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('teacher_login')}?next={reverse('teacher_dashboard')}",
        )

    def test_student_session_cannot_open_teacher_dashboard(self):
        session = self.client.session
        session["role"] = "student"
        session["user_id"] = self.student.pk
        session["username"] = self.student.username
        session.save()

        response = self.client.get(reverse("teacher_dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('teacher_login')}?next={reverse('teacher_dashboard')}",
        )

    def test_unverified_teacher_session_is_rejected(self):
        self.teacher.is_verified = False
        self.teacher.save(update_fields=["is_verified"])
        session = self.client.session
        session["role"] = "teacher"
        session["user_id"] = self.teacher.pk
        session["username"] = self.teacher.username
        session.save()

        response = self.client.get(reverse("teacher_dashboard"))

        self.assertRedirects(response, reverse("teacher_login"))
