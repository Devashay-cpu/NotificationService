from sqlalchemy.orm import Session

from app.repositories.get_notification_repository import (
    get_notification_by_id,
    get_notifications_by_user
)
from app.exceptions.custom_exceptions import NotificationNotFoundException

def fetch_notification(db, notification_id):

    notification = get_notification_by_id(db, notification_id)

    if notification is None:
        raise NotificationNotFoundException(
            "Notification not found"
        )

    return notification


def fetch_user_notifications(db: Session, user_id: int):
    return get_notifications_by_user(db, user_id)