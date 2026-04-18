# Task Tracker

A simple Django task management app. Create, view, update, complete, and delete tasks.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000

## Admin

```bash
python manage.py createsuperuser
# then visit http://127.0.0.1:8000/admin
```

## Tests

```bash
pytest                          # all tests
pytest tasks/tests.py::test_task_create_view   # single test
```

## SonarQube (GitHub Actions)

Add these in your repository settings:

| Type | Key | Value |
|------|-----|-------|
| Secret | `SONAR_TOKEN` | Your SonarQube token |
| Variable | `SONAR_HOST_URL` | e.g. `https://sonarcloud.io` |

The `sonarqube.yml` workflow runs automatically on push and PR, generating a coverage report before scanning.
