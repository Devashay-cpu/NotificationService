from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.config.database import Base


class NotificationLog(Base):
    __tablename__ = "notification_logs"

    id = Column(Integer, primary_key=True, index=True)

    notification_id = Column(Integer, ForeignKey("notifications.id"))

    status = Column(String)

    error_message = Column(String)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())