from sqlalchemy.orm import Session

from app.repositories.preference_repository import create_preference


def register_preference(db: Session, user_id: int, preference):
    return create_preference(
        db,
        user_id,
        preference.email_enabled,
        preference.sms_enabled,
        preference.push_enabled,
    )