from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("ai_exam_app", "0005_teacher_billing")]

    operations = [
        migrations.AlterField(
            model_name="student",
            name="semester",
            field=models.CharField(blank=True, choices=[("1", "1st Semester"), ("2", "2nd Semester"), ("3", "3rd Semester"), ("4", "4th Semester"), ("5", "5th Semester"), ("6", "6th Semester"), ("7", "7th Semester"), ("8", "8th Semester")], max_length=2),
        ),
        migrations.AlterField(model_name="student", name="department", field=models.CharField(blank=True, max_length=100)),
        migrations.AlterField(model_name="teacher", name="department", field=models.CharField(blank=True, max_length=100)),
        migrations.AlterField(model_name="student", name="registration_number", field=models.CharField(blank=True, max_length=50, null=True, unique=True)),
        migrations.AlterField(model_name="student", name="roll_number", field=models.CharField(blank=True, max_length=50, null=True, unique=True)),
        migrations.AlterField(model_name="student", name="gender", field=models.CharField(blank=True, choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")], max_length=10)),
        migrations.AlterField(model_name="student", name="phone_no", field=models.CharField(blank=True, max_length=15)),
        migrations.AlterField(model_name="teacher", name="employee_id", field=models.CharField(blank=True, max_length=50, null=True, unique=True)),
        migrations.AlterField(model_name="teacher", name="age", field=models.IntegerField(blank=True, null=True)),
        migrations.AlterField(model_name="teacher", name="address", field=models.TextField(blank=True)),
        migrations.AlterField(model_name="teacher", name="phone_no", field=models.CharField(blank=True, max_length=15)),
        migrations.AlterField(model_name="exam", name="ai_enabled", field=models.BooleanField(default=False)),
        migrations.AlterField(model_name="exam", name="face_detection", field=models.BooleanField(default=False)),
        migrations.AddConstraint(
            model_name="answer",
            constraint=models.UniqueConstraint(fields=("attempt", "question"), name="unique_answer_per_attempt_question"),
        ),
    ]
