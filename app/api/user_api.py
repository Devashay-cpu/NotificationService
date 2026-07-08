from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import register_user
from app.config.database import get_db
from app.services.notification_service import fetch_user_notifications
from app.schemas.notification import NotificationResponse
from typing import List

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse)
def create(user: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, user)

@router.get("/{user_id}/notifications",
            response_model=List[NotificationResponse])
def get_user_notifications(
        user_id: int,
        db: Session = Depends(get_db)
):
    return fetch_user_notifications(db, user_id)