# INSIGHT project guidance

## Stack and map

- Django 5.1 with Python 3.10, SQLite locally, and PostgreSQL through `DATABASE_URL` in deployment.
- `ai_exam_app/models.py` stores teacher/student accounts, exams, questions, attempts, answers, alerts, and Razorpay payment records.
- `ai_exam_app/views.py` handles role-based web flows, exam access, teacher billing, AI question drafting, and reports.
- `ai_exam_app/ai/` contains object detection, gaze tracking, and violation scoring helpers.
- `ai_exam_app/templates/` contains the public site and teacher, student, and administrator pages.
- `ai_exam_project/settings.py` owns environment-based deployment and optional OpenAI/Razorpay settings.

## Useful commands

- Install: `python -m pip install -r requirements.txt`
- Update schema: `python manage.py migrate`
- Run locally: `python manage.py runserver`
- Collect production static assets: `python manage.py collectstatic --noinput`

## Working rules

- Keep the existing student and teacher role boundaries on every new view.
- Keep OpenAI and Razorpay secrets server-side; never add them to templates, JavaScript, or Git.
- Verify Razorpay signatures before granting credits or extending teacher access.
- Preserve the 10-creation trial and consume paid credits only when an exam is successfully saved.
- Treat AI-generated answers and proctoring alerts as review aids. Teachers make the final decisions.
- Preserve the original extracted project; this repository is the challenge copy.
