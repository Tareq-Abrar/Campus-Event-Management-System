# Campus Event Management System

A small Flask + SQLite web app for campus event creation and student registration.

## Five modules
1. Event Management: create and list events.
2. User Management: create/reuse student records.
3. Registration: register students and reject duplicate registrations.
4. Notification: notify subscribed observers after successful registration.
5. Reporting: show event, student and registration counts.

## Run on Windows using Git Bash
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Automated tests and coverage
```bash
pytest -v -m "not selenium"
coverage run -m pytest -m "not selenium"
coverage report -m
```

## Optional Selenium test
Install Chrome, start the app in one terminal, then run in another: `RUN_SELENIUM=1 pytest -m selenium -v`.

## Patterns
- Singleton (creational): one Database gateway per database path.
- Factory (creational): EventFactory validates and constructs Event objects.
- Observer (behavioral): NotificationManager broadcasts registration notifications.

## Process model
Incremental model: develop and test the five modules in small increments.

## New tool
GitHub Actions CI installs dependencies, runs non-browser tests and reports coverage on pushes and pull requests.

## Limitations
Academic prototype only: no authentication, email/SMS delivery, role-based access or production security hardening.
Project status: Registration module completed