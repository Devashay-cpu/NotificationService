from sqlalchemy.orm import Session
from app.models.preference import UserPreference


def create_preference(
    db: Session,
    user_id: int,
    email_enabled: bool,
    sms_enabled: bool,
    push_enabled: bool,
):
    preference = UserPreference(
        user_id=user_id,
        email_enabled=email_enabled,
        sms_enabled=sms_enabled,
        push_enabled=push_enabled,
    )

    db.add(preference)
    db.commit()
    db.refresh(preference)

    return preference