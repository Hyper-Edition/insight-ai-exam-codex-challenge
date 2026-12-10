from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("ai_exam_app", "0005_teacher_billing")]

    operations = [
        migrations.AddField(
            model_name="exam",
            name="target_department",
            field=models.CharField(blank=True, help_text="Optional department/class cohort allowed to take this exam", max_length=100),
        ),
        migrations.AddField(
            model_name="exam",
            name="target_semester",
            field=models.CharField(blank=True, choices=[("", "All semesters"), ("1", "1st Semester"), ("2", "2nd Semester"), ("3", "3rd Semester"), ("4", "4th Semester"), ("5", "5th Semester"), ("6", "6th Semester"), ("7", "7th Semester"), ("8", "8th Semester")], max_length=2),
        ),
        migrations.AddConstraint(
            model_name="answer",
            constraint=models.UniqueConstraint(fields=("attempt", "question"), name="unique_answer_per_attempt_question"),
        ),
    ]
