from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('ai_exam_app', '0003_passwordresetrequest')]

    operations = [
        migrations.AlterField(
            model_name='question',
            name='correct_option',
            field=models.TextField(blank=True, null=True),
        ),
    ]
