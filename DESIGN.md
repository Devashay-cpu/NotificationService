# Notification Service Design

# High Level Architecture

                Client
                   |
                   |
             FastAPI API
                   |
        ---------------------
        |         |         |
   User API   Notification API   Preference API
        |         |         |
        ---------------------
                   |
              Service Layer
                   |
              Repository Layer
                   |
             PostgreSQL Database

Notification processing is delegated to channel-specific workers.

---------------------------------------

Workers

Notification Service

        |
   -------------------
   |        |        |
 Email    SMS      Push
 Worker   Worker    Worker

---------------------------------------

Database Schema

Users

- id
- name
- email
- phone

User Preferences

- id
- user_id
- email_enabled
- sms_enabled
- push_enabled

Notifications

- id
- user_id
- priority
- title
- message
- status
- retry_count
- created_at

Notification Logs

- id
- notification_id
- status
- error_message
- timestamp

---------------------------------------

Retry Mechanism

Every failed notification is retried automatically.

Maximum Retry Count = 3

Retry Delay

Retry 1 → 1 second

Retry 2 → 2 seconds

Retry 3 → 4 seconds

If all retries fail:

Status = FAILED

A log entry is created.

---------------------------------------

Rate Limiting

Maximum requests per user

100 Notifications / Hour

Current implementation uses an in-memory rate limiter.

---------------------------------------

Scalability

The architecture separates

- API
- Service
- Repository
- Worker

This allows horizontal scaling.

Future improvements

- Redis Queue
- Celery Workers
- RabbitMQ
- Kafka

---------------------------------------

Trade-offs

For simplicity,

External Email/SMS providers are mocked.

Rate limiting is implemented in memory.

Retry processing is synchronous.

Production deployment would replace these components with distributed services.