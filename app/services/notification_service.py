from sqlalchemy.orm import Session
import time

from app.utils.logger import logger
from app.utils.priority import validate_priority
from app.utils.rate_limiter import check_rate_limit

from app.exceptions.custom_exceptions import (
    InvalidChannelException,
    RateLimitExceededException,
)

from app.repositories.notification_repository import (
    create_notification,
    get_notification,
    get_user_notifications,
    update_notification_status,
    create_notification_log,
    increment_retry_count,
)

from app.workers.email_worker import send_email
from app.workers.sms_worker import send_sms
from app.workers.push_worker import send_push
from app.schemas.notification import NotificationCreate

def fetch_notification(db: Session, notification_id: int):
    return get_notification(db, notification_id)


def send_notification(db: Session, notification):

    priority = validate_priority(notification.priority)

    if not check_rate_limit(notification.user_id):
        logger.warning(
            f"Rate limit exceeded for user {notification.user_id}"
        )

        raise RateLimitExceededException(
            "Rate limit exceeded. Maximum 100 notifications per hour."
        )

    saved = create_notification(
        db=db,
        user_id=notification.user_id,
        channel=notification.channel,
        priority=priority,
        title=notification.title,
        message=notification.message,
    )

    max_retries = 3

    for attempt in range(max_retries):

        try:

            if saved.channel.upper() == "EMAIL":
                send_email(saved)

                logger.info(
                    f"EMAIL notification sent successfully. "
                    f"User={saved.user_id}, Notification ID={saved.id}, Channel={saved.channel}"
                )

            elif saved.channel.upper() == "SMS":
                send_sms(saved)

                logger.info(
                    f"EMAIL notification sent successfully. "
                    f"User={saved.user_id}, Notification ID={saved.id}, Channel={saved.channel}"
                )

            elif saved.channel.upper() == "PUSH":
                send_push(saved)

                logger.info(
                    f"EMAIL notification sent successfully. "
                    f"User={saved.user_id}, Notification ID={saved.id}, Channel={saved.channel}"
                )

            else:
                raise InvalidChannelException("Invalid notification channel")

            update_notification_status(
                db,
                saved.id,
                "SENT",
            )

            create_notification_log(
                db,
                saved.id,
                "SENT",
            )

            return saved

        except Exception as e:

            increment_retry_count(db, saved.id)

            logger.warning(
                f"Retry {attempt + 1} for notification {saved.id}. Reason: {e}"
            )

            create_notification_log(
                db,
                saved.id,
                f"RETRY {attempt + 1}",
                str(e),
            )

            if attempt == max_retries - 1:

                update_notification_status(
                    db,
                    saved.id,
                    "FAILED",
                )

                logger.error(
                    f"Notification {saved.id} failed after retries. Error: {e}"
                )

                create_notification_log(
                    db,
                    saved.id,
                    "FAILED",
                    str(e),
                )

                return saved

            time.sleep(2 ** attempt)

    return saved


def fetch_user_notifications(db: Session, user_id: int):
    return get_user_notifications(db, user_id)


def send_batch_notifications(db: Session, batch):

    result = []

    for user_id in batch.user_ids:

        notification = NotificationCreate(
            user_id=user_id,
            channel=batch.channel,
            priority=batch.priority,
            title=batch.title,
            message=batch.message
        )

        result.append(
            send_notification(db, notification)
        )

    return result