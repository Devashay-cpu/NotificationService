from sqlalchemy.orm import Session
from app.models.notification import Notification


def get_notification_by_id(db: Session, notification_id: int):
    return (
        db.query(Notification)
        .filter(Notification.id == notification_id)
        .first()
    )


def get_notifications_by_user(db: Session, user_id: int):
    return (
        db.query(Notification)
        .filter(Notification.user_id == user_id)
        .all()
    )