from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


def backfill_trial_creations(apps, schema_editor):
    Teacher = apps.get_model("ai_exam_app", "Teacher")
    Exam = apps.get_model("ai_exam_app", "Exam")
    database = schema_editor.connection.alias
    for teacher in Teacher.objects.using(database).all().iterator():
        created = Exam.objects.using(database).filter(teacher_id=teacher.pk).count()
        Teacher.objects.using(database).filter(pk=teacher.pk).update(trial_exam_creations=created)


class Migration(migrations.Migration):
    dependencies = [("ai_exam_app", "0004_question_correct_option_text")]

    operations = [
        migrations.AddField(
            model_name="teacher",
            name="trial_exam_creations",
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AddField(
            model_name="teacher",
            name="paid_exam_credits",
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AddField(
            model_name="teacher",
            name="subscription_expires_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.CreateModel(
            name="BillingPayment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("purpose", models.CharField(choices=[("exam_credit", "Single exam credit"), ("monthly_pass", "30-day teacher pass")], max_length=20)),
                ("amount_paise", models.PositiveIntegerField()),
                ("status", models.CharField(choices=[("pending", "Pending"), ("paid", "Paid")], default="pending", max_length=10)),
                ("razorpay_order_id", models.CharField(max_length=80, unique=True)),
                ("razorpay_payment_id", models.CharField(blank=True, max_length=80, null=True, unique=True)),
                ("paid_at", models.DateTimeField(blank=True, null=True)),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now)),
                ("teacher", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="payments", to="ai_exam_app.teacher")),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.RunPython(backfill_trial_creations, migrations.RunPython.noop),
    ]
