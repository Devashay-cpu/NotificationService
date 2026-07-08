from sqlalchemy.orm import Session
from app.models.user import User

def create_user(
    db: Session,
    name: str,
    email: str,
    phone: str
):
    user = User(
        name=name,
        email=email,
        phone=phone
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user