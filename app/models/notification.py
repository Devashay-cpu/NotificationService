from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.config.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    channel = Column(String, nullable=False)

    priority = Column(String, nullable=False)

    title = Column(String, nullable=False)

    message = Column(String, nullable=False)

    status = Column(String, default="PENDING")

    retry_count = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())