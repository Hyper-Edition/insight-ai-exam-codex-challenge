from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Basic pages
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout, name='logout'),

    # Admin section
    path('admin/login/', views.admin_login, name='admin_login'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/teachers/', views.teacher_management, name='teacher_management'),
    path('admin/approve-teacher/<int:teacher_id>/', views.approve_teacher, name='approve_teacher'),
    path('admin/reject-teacher/<int:teacher_id>/', views.reject_teacher, name='reject_teacher'),
    path('admin/students/', views.student_management, name='student_management'),
    path('admin/block-student/<int:student_id>/', views.block_student, name='block_student'),
    path('admin/unblock-student/<int:student_id>/', views.unblock_student, name='unblock_student'),
    path('admin/activity-log/', views.activity_log, name='activity_log'),
    path('admin/cheating-evidence/', views.cheating_evidence, name='cheating_evidence'),
    path('admin/exam-monitoring/', views.exam_monitoring, name='exam_monitoring'),
    path('admin/disable-exam/<int:exam_id>/', views.disable_exam, name='disable_exam'),
    path('admin/enable-exam/<int:exam_id>/', views.enable_exam, name='enable_exam'),
    path('admin/delete-teacher/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
    path('admin/delete-student/<int:student_id>/', views.delete_student, name='delete_student'),
    path('admin/export-activity-log-excel/', views.export_activity_log_excel, name='export_activity_log_excel'),
    path('admin/export-students/', views.export_students_list, name='export_students_list'),
    path('admin/contact-reply/<int:msg_id>/', views.admin_reply_contact, name='admin_reply_contact'),
    path('admin/export-evidence/', views.export_evidence, name='export_evidence'),
    path('admin/delete-evidence/<int:evidence_id>/', views.delete_evidence, name='delete_evidence'),

    # Registration & Login
    path('student/register/', views.stud_reg, name='student_registration'),
    path('teacher/register/', views.teach_reg, name='teacher_registration'),
    path('student/login/', views.stud_login, name='student_login'),
    path('teacher/login/', views.teach_login, name='teacher_login'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('password-reset/<str:token>/', views.password_reset_confirm, name='password_reset_confirm'),

    # Dashboards
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),

    # ========== NEW: Profile Pages ==========
    path('student/profile/', views.student_profile, name='student_profile'),
    path('teacher/profile/', views.teacher_profile, name='teacher_profile'),

    # Teacher: Exam Management
    path('teacher/create-exam/', views.create_exam, name='create_exam'),
    path('teacher/exam/<int:exam_id>/publish/', views.exam_publish, name='exam_publish'),
    path('teacher/exam/<int:exam_id>/publish-now/', views.publish_exam, name='publish_exam'),
    path('teacher/exam/<int:exam_id>/unpublish/', views.unpublish_exam, name='unpublish_exam'),
    path('teacher/exam/<int:exam_id>/questions/', views.question_management, name='question_management'),
    path('teacher/evaluation/<int:attempt_id>/', views.evaluation, name='evaluation'),
    path('teacher/cheating-report/', views.cheating_report, name='cheating_report'),
    path('teacher/payment/', views.teacher_payment, name='teacher_payment'),
    path('teacher/payment/start/', views.start_teacher_checkout, name='start_teacher_checkout'),
    path('teacher/payment/verify/', views.verify_teacher_payment, name='verify_teacher_payment'),
    path('webhooks/razorpay/', views.razorpay_webhook, name='razorpay_webhook'),
    path('teacher/question/<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('teacher/question/<int:question_id>/delete/', views.delete_question, name='delete_question'),
    path('teacher/exam/<int:exam_id>/edit/', views.edit_exam, name='edit_exam'),
    path('teacher/exam/<int:exam_id>/gradebook.csv', views.export_exam_gradebook, name='export_exam_gradebook'),
    path('teacher/exam/<int:exam_id>/delete/', views.delete_exam, name='delete_exam'),
    path('teacher/violation-analytics/', views.violation_analytics, name='violation_analytics'),
    # Teacher: Export Reports
    path('teacher/export-violations/', views.export_violations_report, name='export_violations_report'),

    # Student: Exam Taking
    path('student/enter-exam/', views.enter_exam_code, name='enter_exam_code'),
    path('exam/<int:exam_id>/', views.exam_page, name='exam_page'),
    path('exam/<int:exam_id>/submit/', views.submit_exam, name='submit_exam'),
    path('exam/<int:exam_id>/autosave/', views.autosave_exam_answer, name='autosave_exam_answer'),
    path('exam/<int:exam_id>/result/', views.result_page, name='result_page'),
    path('student/exam-list/', views.exam_list, name='exam_list'),
    path('student/results/', views.results_overview, name='results_overview'),
    path('exam/<int:exam_id>/result/download/', views.download_result_pdf, name='download_result_pdf'),
    path('api/get-violation-count/<int:exam_id>/', views.get_violation_count, name='get_violation_count'),
    path('api/teacher/generate-questions/', views.generate_questions, name='generate_questions'),

    # Live Monitoring (Teacher)
    path('teacher/monitor/<int:exam_id>/', views.monitor_dashboard, name='monitor_dashboard'),

    # AI Detection APIs
    path('api/log-cheating/', views.log_cheating_event, name='log_cheating'),
    path('api/detect-objects/', views.detect_objects, name='detect_objects'),
    path('api/detect-gaze/', views.detect_gaze, name='detect_gaze'),
    path('api/detect-faces/', views.detect_multiple_faces, name='detect_faces'),

    # ========== NEW: Violation Evidence Review ==========
    path('teacher/violation/<int:violation_id>/', views.violation_detail, name='violation_detail'),

     # ========== NEW: Unified AI Monitoring (Object + Gaze) ==========
    path('ai_monitor/', views.ai_monitor_frame, name='ai_monitor_frame'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
