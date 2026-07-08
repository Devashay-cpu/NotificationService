from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base


class UserPreference(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    email_enabled = Column(Boolean, default=True)

    sms_enabled = Column(Boolean, default=True)

    push_enabled = Column(Boolean, default=True)

    user = relationship("User")