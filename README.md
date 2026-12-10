# INSIGHT · AI-assisted online exams

INSIGHT is a Django web application for teachers to create and share online exams, and for students to take exams and review their scores and history. It is based on the existing Insight AI Exam Proctoring System and is being developed as a GeeksforGeeks × OpenAI Build with Codex challenge project.

## What it does

- **Teacher workspace:** create exams and questions, schedule and publish them, manage submissions, review monitoring alerts, and grade written answers.
- **Student workspace:** register and sign in, join by teacher-issued code or direct exam link, take timed exams, and view/download score history.
- **Flexible workflows:** share exams with any audience using a code or direct link, autosave answers for recovery after a refresh or connection interruption, and export a per-exam CSV gradebook.
- **AI support:** draft questions from a topic through the OpenAI API; optional face, gaze, object, and browser-event monitoring can flag activity for teacher review.
- **Teacher trial and billing:** the first 10 exam creations are free. After that, a teacher can use a single-exam credit or a 30-day pass. The pass is prepaid and renewed manually.
- **Payment checkout:** Razorpay order creation and payment-signature verification. Credits or a pass are only activated after the server verifies the payment signature.

AI drafts and proctoring signals are suggestions for teacher review. They should not be treated as proof of misconduct or used as the sole basis for a student outcome.

## Local setup

The project uses Python 3.10 for the supported Windows setup. Both dependency files include the original proctoring stack: face verification, face-count detection, YOLO object detection, gaze tracking, and browser-event monitoring. The included dlib wheel is for 64-bit Windows with Python 3.10. Other operating systems may need a platform-specific dlib installation.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
```

Set a private `SECRET_KEY` and `ADMIN_PASSWORD` in `.env`. For the supported Windows setup, install the included dlib wheel, then the application packages:

```powershell
python -m pip install .\dlib-19.22.99-cp310-cp310-win_amd64.whl
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

`VISION_FEATURES_ENABLED=true` makes proctoring choices available when teachers create exams. Face checks are enabled for student sign-in by default in `.env.example`; set `REQUIRE_FACE_LOGIN=false` if you want password-only sign-in. Students need to allow camera access for the exam checks selected by their teacher. Alerts are review aids, not automated findings of misconduct.

Open <http://127.0.0.1:8000/>. SQLite is used locally by default. Webcam access requires browser permission and a secure context (localhost or HTTPS).

## Optional integrations

### AI question drafting

Set `OPENAI_API_KEY` on the server. `OPENAI_MODEL` defaults to `gpt-5.4-mini` and can be changed to another model available to your API project. The key is read only by the server and is never sent to the browser. Each teacher is limited to five draft requests per minute; one request can draft up to ten questions. A teacher must review and edit generated questions and answers before creating or publishing an exam.

OpenAI API usage is billed separately by the API account. A ChatGPT Plus plan does not configure an API key for this website.

### Teacher payments

Set `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, and `RAZORPAY_WEBHOOK_SECRET` in the server environment. In the Razorpay dashboard, configure the webhook URL as `https://your-domain/webhooks/razorpay/` and subscribe to `payment.captured`. Use Razorpay test credentials while developing and live credentials only after configuring the merchant account. Without API keys, checkout remains disabled and no simulated payment is accepted.

Prices are configurable through `TEACHER_EXAM_PRICE_PAISE` and `TEACHER_MONTHLY_PRICE_PAISE`. The example values are ₹99 per exam and ₹499 per 30-day pass; replace them with the platform's approved prices before enabling live checkout. The pass lasts 30 days and does not auto-renew.

## Deployment

The repository includes a Render Blueprint in `render.yaml`. It installs the full proctoring stack and enables the original exam monitoring methods. The blueprint uses PostgreSQL and WhiteNoise for static assets and generates an admin password; retrieve it from the Render service environment settings. Add `OPENAI_API_KEY` there to enable AI question drafts. Keep `.env` and all service keys out of Git.

Render's free web service sleeps after inactivity. Its free PostgreSQL database expires after 30 days, and local media files (including face-enrollment photos and alert screenshots) are temporary. Use durable private media storage and a persistent database before collecting real user data. Email notifications use the optional SMTP settings in `.env.example`.

## Tests and continuous integration

The focused Django test suite covers exam sharing codes, active exam windows, mark totals, public access, and teacher/student role boundaries. Run it with the full local dependencies installed:

```powershell
python manage.py test
python manage.py check
```

GitHub Actions runs those checks for every push and pull request using the lightweight test dependencies in `requirements-ci.txt`. That CI job does not install the optional computer-vision packages; the full local and deployment dependency files remain the source of truth for proctoring.

## Challenge submission materials

- Public source and commit history: <https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge>
- Codex lifecycle evidence pack: [docs/CODEX_EVIDENCE.md](docs/CODEX_EVIDENCE.md)
- Runnable release: follow [Local setup](#local-setup). The current free Render deployment cannot build the full dlib face-recognition stack within its memory limit, so the live URL is not presented as a working release.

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
