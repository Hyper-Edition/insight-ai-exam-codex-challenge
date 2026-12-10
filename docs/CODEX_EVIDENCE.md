# INSIGHT · Codex challenge evidence pack

This page is the project's evidence index. Keep claims tied to code, commit history, CI runs, and screenshots; update statuses as new evidence becomes available. Do not include API keys, payment credentials, or student data.

## Submission details

- **Project:** INSIGHT · AI-assisted online exams
- **Public repository:** https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge
- **Problem:** people who teach or train need to create and share exams with a broad audience; learners need a straightforward way to join and review results.
- **Workshop attendance date:** not available in this workspace; enter the date shown on the user's workshop registration before submitting.
- **Codex account email:** `abdurrahmanibnebrahim24@gmail.com` (provided in the submission form).
- **Codex model / reasoning effort:** GPT-6 for this current work; the session does not expose a reasoning-effort value. Add the exact model and effort shown in the Codex session for earlier project stages if the submission requires them.
- **Live release:** the free Render build for the full face-recognition stack failed because the build exceeded Render's 8 GB memory limit. Use the documented local runnable setup until a compatible host is configured; do not submit the Render URL as a working release.

## Lifecycle evidence

| Required stage | Work and evidence | Status |
| --- | --- | --- |
| Understand | The project brief defined teacher and student workflows, open access for different audiences, exam sharing, score history, and a 10-exam teacher trial. The existing repository was inventoried before adapting it. | Complete; brief and repository history are the evidence. |
| Plan | `AGENTS.md`, the project map in `README.md`, and [architecture.svg](architecture.svg) describe the app boundaries and integration choices. | Complete; repository files. |
| Build | Existing Django teacher/student workflows, exam sharing, AI question drafting, billing, and original proctoring signals are retained in the public challenge repository. Deployment fixes and feature restoration are recorded in commits including [a3e4b71](https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge/commit/a3e4b71) and [6d6138d](https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge/commit/6d6138d). | Complete for the repository build; full proctoring deployment remains blocked by the free host's build-memory cap. |
| Test | Django tests cover share-code creation, exam active windows, mark totals, public homepage access, and teacher/student route boundaries. Local run: `python manage.py test` passed all 8 tests; `python manage.py check` passed with no issues. The [first GitHub Actions run](https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge/actions/runs/48500324774) passed. | Complete for this test suite; it does not cover every payment, AI, or proctoring integration. |
| Review | Reviewed role checks, server-side secrets, billing signature requirements, trial behavior, proctoring caveats, deployment variables, and hosting constraints. A GitHub push notice reported 262 dependency vulnerability alerts (18 critical, 130 high, 96 moderate, 18 low) on the default branch. | In progress; dependency alerts need triage and remediation before real-user launch. Attach a code-review report or review PR before claiming completion. |
| Document | Setup, optional service keys, hosting behavior, architecture, tests, and known limitations are documented in `README.md`, `AGENTS.md`, and this evidence pack. | Complete. |
| Ship | Public source and history are available at the repository URL. The attempted free Render deployment could not build the dlib stack, and no live working release has been verified. | Source shipped; runnable local release documented; live deployment blocked. |
| Automate | GitHub Actions is configured to run Django tests and configuration checks on each push and pull request. The [first run](https://github.com/Hyper-Edition/insight-ai-exam-codex-challenge/actions/runs/48500324774) passed. | Complete for test and configuration checks. |

## Reproducible local run

Follow the [README setup instructions](../README.md#local-setup) to create the supported Python environment and run migrations. The local app uses SQLite by default. OpenAI question drafting and Razorpay checkout need separate server-side credentials; neither is simulated when credentials are absent.

## Evidence to attach before submission

1. Replace the workshop attendance date above with the actual date.
2. Add a screenshot of teacher exam creation and the generated share code, with any personal data removed.
3. Add a screenshot of the student exam flow and score history using test accounts.
4. Add the passing GitHub Actions run link and a completed code-review reference.
5. Confirm that the submission's runnable release link opens on a clean machine. The current Render URL does not meet this check.
6. Record model and reasoning effort for each major stage from the corresponding Codex sessions; do not infer missing values.
