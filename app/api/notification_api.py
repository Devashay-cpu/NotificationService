from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.schemas.notification import (
    NotificationCreate,
    NotificationResponse,
    BatchNotificationCreate,
)

from app.services.notification_service import (
    send_notification,
    fetch_notification,
    send_batch_notifications,
)

from app.services.get_notification_service import (
    fetch_user_notifications,
)

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


# Create single notification
@router.post("/", response_model=NotificationResponse)
def create_notification(
    notification: NotificationCreate,
    db: Session = Depends(get_db)
):
    return send_notification(db, notification)


# Get notification by ID
@router.get("/{notification_id}", response_model=NotificationResponse)
def get_notification(
    notification_id: int,
    db: Session = Depends(get_db)
):
    notification = fetch_notification(db, notification_id)

    if notification is None:
        raise HTTPException(
            status_code=404,
            detail="Notification not found"
        )

    return notification


# Get all notifications of one user
@router.get("/user/{user_id}")
def get_user_notifications(
    user_id: int,
    db: Session = Depends(get_db)
):
    return fetch_user_notifications(db, user_id)


# Batch notification
@router.post("/batch/")
def create_batch_notifications(
    batch: BatchNotificationCreate,
    db: Session = Depends(get_db)
):
    return send_batch_notifications(db, batch)