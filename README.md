# Notification Service

## Overview

A scalable Notification Service built using FastAPI that supports sending notifications through multiple channels including Email, SMS, and Push Notifications.

The application supports:

- Email Notifications
- SMS Notifications
- Push Notifications
- User Preferences
- Notification Priority
- Retry Mechanism
- Delivery Tracking
- Notification Logs
- Rate Limiting
- Batch Notifications

---

## Tech Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn

---

## Project Structure

```
app/
│
├── api/
├── config/
├── exceptions/
├── models/
├── repositories/
├── schemas/
├── services/
├── utils/
├── workers/
│
logs/
docs/
```

---

## Installation

Clone repository

```bash
git clone <repo-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Database

Create PostgreSQL database

```
notification_db
```

Update

```
DATABASE_URL
```

inside

```
.env
```

---

## Run Project

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

## APIs

### User

POST /users/

### Preferences

POST /users/{id}/preferences

### Notification

POST /notifications/

GET /notifications/{id}

GET /notifications/user/{user_id}

### Batch Notification

POST /notifications/batch/

---

## Features

✔ Email Notifications

✔ SMS Notifications

✔ Push Notifications

✔ Priority Validation

✔ Retry Mechanism

✔ Delivery Logs

✔ Rate Limiting

✔ Batch Notification

---

## Assumptions

- External Email/SMS providers are mocked.
- PostgreSQL is used for persistent storage.
- Retry count is limited to 100.(I can changes also)
- Rate limiting is implemented in-memory.
