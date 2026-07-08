from sqlalchemy.orm import Session
from app.models.notification import Notification
from app.models.notification_log import NotificationLog


def create_notification(
    db: Session,
    user_id: int,
    channel: str,
    priority: str,
    title: str,
    message: str,
):
    notification = Notification(
        user_id=user_id,
        channel=channel,
        priority=priority,
        title=title,
        message=message,
    )

    db.add(notification)
    db.commit()
    db.refresh(notification)

    return notification


def get_notification(db: Session, notification_id: int):
    return (
        db.query(Notification)
        .filter(Notification.id == notification_id)
        .first()
    )


def get_user_notifications(db: Session, user_id: int):
    return (
        db.query(Notification)
        .filter(Notification.user_id == user_id)
        .all()
    )


def update_notification_status(db: Session, notification_id: int, status: str):
    notification = (
        db.query(Notification)
        .filter(Notification.id == notification_id)
        .first()
    )

    if notification:
        notification.status = status
        db.commit()
        db.refresh(notification)

    return notification


def create_notification_log(
    db: Session,
    notification_id: int,
    status: str,
    error_message: str = None,
):
    log = NotificationLog(
        notification_id=notification_id,
        status=status,
        error_message=error_message,
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log

def increment_retry_count(db: Session, notification_id: int):
    notification = (
        db.query(Notification)
        .filter(Notification.id == notification_id)
        .first()
    )

    if notification:
        notification.retry_count += 1
        db.commit()
        db.refresh(notification)

    return notification