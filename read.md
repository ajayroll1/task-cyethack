# Cyethack Threat Monitoring Backend

Backend API system for ingesting security threats and auto-generating alerts.

## Tech Stack
- Python
- Django
- Django REST Framework
- JWT Authentication
- PostgreSQL / SQLite
- Swagger Docs
- Docker Ready

## Features
- Secure JWT login
- Role based access (Admin / Analyst)
- Threat ingestion API
- Automatic alert generation
- Alert filtering & status update
- Pagination & rate limiting
- Swagger API docs

## Setup

```bash
git clone <your_repo>
cd cyethack_backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


| API               | Method |
| ----------------- | ------ |
| /api/token/       | POST   |
| /api/events/      | POST   |
| /api/alerts/      | GET    |
| /api/alerts/<id>/ | PATCH  |
| /swagger/         | GET    |
