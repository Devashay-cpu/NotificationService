from sqlalchemy.orm import Session
from app.repositories.user_repository import create_user

def register_user(db: Session, user):
    return create_user(
        db,
        user.name,
        user.email,
        user.phone
    )

