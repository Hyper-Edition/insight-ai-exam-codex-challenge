# INSIGHT · AI-assisted online exams

INSIGHT is a Django web application for teachers to create and share online exams, and for students to take exams and review their scores and history. It is based on the existing Insight AI Exam Proctoring System and is being developed as a GeeksforGeeks × OpenAI Build with Codex challenge project.

## What it does

- **Teacher workspace:** create exams and questions, schedule and publish them, manage submissions, review monitoring alerts, and grade written answers.
- **Student workspace:** register and sign in, join by teacher-issued code or direct exam link, take timed exams, and view/download score history.
- **Classroom workflows:** assign an exam to a department and semester, autosave student answers for recovery after a refresh or connection interruption, and export a per-exam CSV gradebook for school records.
- **AI support:** draft questions from a topic through the OpenAI API; optional face, gaze, object, and browser-event monitoring can flag activity for teacher review.
- **Teacher trial and billing:** the first 10 exam creations are free. After that, a teacher can use a single-exam credit or a 30-day pass. The pass is prepaid and renewed manually.
- **Payment checkout:** Razorpay order creation and payment-signature verification. Credits or a pass are only activated after the server verifies the payment signature.

AI drafts and proctoring signals are suggestions for teacher review. They should not be treated as proof of misconduct or used as the sole basis for a student outcome.

## Local setup

The project uses Python 3.10. Computer-vision dependencies can need platform-specific installation support; the included dlib wheel is for 64-bit Windows with Python 3.10.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
```

Set a private `SECRET_KEY` and `ADMIN_PASSWORD` in `.env`. For the supported Windows setup, install dlib before the remaining packages:

```powershell
python -m pip install .\dlib-19.22.99-cp310-cp310-win_amd64.whl
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. SQLite is used locally by default. Webcam access requires browser permission and a secure context (localhost or HTTPS).

## Optional integrations

### AI question drafting

Set `OPENAI_API_KEY` on the server. `OPENAI_MODEL` defaults to `gpt-5.4-mini` and can be changed to another model available to your API project. The key is read only by the server and is never sent to the browser. Each teacher is limited to five draft requests per minute; one request can draft up to ten questions. A teacher must review and edit generated questions and answers before creating or publishing an exam.

OpenAI API usage is billed separately by the API account. A ChatGPT Plus plan does not configure an API key for this website.

### Teacher payments

Set `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, and `RAZORPAY_WEBHOOK_SECRET` in the server environment. In the Razorpay dashboard, configure the webhook URL as `https://your-domain/webhooks/razorpay/` and subscribe to `payment.captured`. Use Razorpay test credentials while developing and live credentials only after configuring the merchant account. Without API keys, checkout remains disabled and no simulated payment is accepted.

Prices are configurable through `TEACHER_EXAM_PRICE_PAISE` and `TEACHER_MONTHLY_PRICE_PAISE`. The example values are ₹99 per exam and ₹499 per 30-day pass; replace them with the platform's approved prices before enabling live checkout. The pass lasts 30 days and does not auto-renew.

## Deployment

Set `DEBUG=False`, a private `SECRET_KEY`, and comma-separated `ALLOWED_HOSTS`. Configure `DATABASE_URL` for PostgreSQL and `REDIS_URL` for live updates across multiple workers. The `Procfile` starts Daphne for HTTP and WebSocket monitoring. Set `ADMIN_USERNAME` and `ADMIN_PASSWORD` for the custom admin login. Keep `.env` and all service keys out of Git.

Uploaded media needs persistent storage in production. Email notifications use the optional SMTP environment settings in `.env.example`.

## Project map

```text
ai_exam_app/
  ai/                  Object, gaze, and violation-scoring helpers
  migrations/          Database schema history, including teacher billing
  static/              Shared CSS, images, and browser JavaScript
  templates/           Teacher, student, admin, and public pages
  consumers.py         Authenticated live monitoring WebSocket
  models.py            Accounts, exams, results, violations, and payments
  urls.py              HTTP routes
  views.py             Account, exam, billing, AI, and reporting behavior
ai_exam_project/
  settings.py          Django, database, integration, and deployment settings
  asgi.py              HTTP and WebSocket entry point
docs/
  architecture.svg     System architecture diagram
  CODEX_EVIDENCE.md    Challenge evidence-pack checklist
```

## License

MIT. See [LICENSE](LICENSE).
