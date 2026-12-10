from django.contrib import admin
from django.contrib import messages
from .models import *
from .models import ContactMessage
from django.shortcuts import redirect
from django.contrib import messages

# ------------------------------------------------------------
#  CUSTOM ADMIN ACTIONS
# ------------------------------------------------------------
def approve_teachers(modeladmin, request, queryset):
    """Approve selected teacher registrations."""
    updated = queryset.update(is_verified=True)
    messages.success(request, f"{updated} teacher(s) successfully approved.")
approve_teachers.short_description = "✅ Approve selected teachers"

def reject_teachers(modeladmin, request, queryset):
    """Reject and delete selected teacher registrations."""
    count = queryset.count()
    queryset.delete()
    messages.warning(request, f"{count} teacher(s) rejected and deleted.")
reject_teachers.short_description = "❌ Reject and delete selected teachers"

# ------------------------------------------------------------
#  TEACHER ADMIN
# ------------------------------------------------------------
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'employee_id',
        'department',
        'email',
        'created_at',
        'is_verified',
        'is_blocked'
    )
    list_editable = ('is_verified', 'is_blocked')   # ✔ inline checkboxes
    list_filter = ('is_verified', 'is_blocked', 'department', 'created_at')
    search_fields = ('full_name', 'employee_id', 'email', 'username')
    actions = [approve_teachers, reject_teachers]
    ordering = ('-created_at',)

# ------------------------------------------------------------
#  OTHER MODELS (keep as is or enhance similarly)
# ------------------------------------------------------------
admin.site.register(Student)
admin.site.register(Exam)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(ExamAttempt)
admin.site.register(CheatingLog)
admin.site.register(BillingPayment)

class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'replied')
    list_filter = ('replied', 'created_at')
    search_fields = ('name', 'email', 'subject')
    actions = ['mark_as_replied']

    def mark_as_replied(self, request, queryset):
        queryset.update(replied=True)
    mark_as_replied.short_description = "Mark selected as replied"

def reply_to_contact(modeladmin, request, queryset):
    if queryset.count() != 1:
        modeladmin.message_user(request, "Please select exactly one message to reply.", level='ERROR')
        return
    msg = queryset.first()
    return redirect('admin_reply_contact', msg_id=msg.id)
reply_to_contact.short_description = "Reply to selected message"

class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'replied')
    list_filter = ('replied', 'created_at')
    search_fields = ('name', 'email', 'subject')
    actions = [reply_to_contact, 'mark_as_replied']

    def mark_as_replied(self, request, queryset):
        queryset.update(replied=True)
    mark_as_replied.short_description = "Mark selected as replied"
